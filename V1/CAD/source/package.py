"""Build local ZIPs without including project notes or slicer working files."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import posixpath
import re

root = Path(__file__).resolve().parents[3]
v1 = root / 'V1'
bench = ('V1/Printing/Legacy/Alternatives/First-leg/',
         'V1/Printing/Legacy/Alternatives/Individual/', 'V1/STL/0', 'V1/CAD/STEP/0')
for name in ['Quadruped-V1', 'V1-first-leg']:
    target = root / (name + '.zip')
    files = [root / 'BOM.md'] if name == 'Quadruped-V1' else []
    for f in sorted(v1.rglob('*')):
        if not f.is_file() or any(p.startswith('.') or p == '__pycache__' for p in f.relative_to(root).parts):
            continue
        path = f.relative_to(root).as_posix()
        if name == 'V1-first-leg' and not (path in ['V1/Assembly/FIRST-LEG.md',
            'V1/Assembly/review/leg.png','V1/CAD/STEP/FR-leg.step'] or
            path.startswith(bench) and 'mirror' not in path):
            continue
        files.append(f)
    with ZipFile(target, 'w', compression=ZIP_DEFLATED, compresslevel=5) as z:
        for f in files:
            path = f.relative_to(root).as_posix()
            if name == 'V1-first-leg' and f.name == 'FIRST-LEG.md':
                z.writestr(path, f.read_text().replace('[full plates](../Printing/)', 'full plates in the main repository'))
            else:
                z.write(f, path)
    with ZipFile(target) as z:
        assert z.testzip() is None
        for f in z.namelist():
            if f.endswith('.md'):
                for link in re.findall(r'\]\(([^)]+)\)', z.read(f).decode()):
                    if link.startswith('https:'):
                        continue
                    ref = posixpath.normpath(posixpath.join(posixpath.dirname(f), link.split('#')[0]))
                    assert ref in z.namelist() or any(t.startswith(ref+'/') for t in z.namelist()), (f,ref)
        print(target.name,len(z.namelist()),target.stat().st_size)
