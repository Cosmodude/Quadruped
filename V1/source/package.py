from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import re,json
root=Path(__file__).resolve().parents[1]
for name in ['Quadruped-V1','V1-first-leg']:
 target=root.parent/(name+'.zip')
 with ZipFile(target,'w',compression=ZIP_DEFLATED,compresslevel=5) as z:
  for f in sorted(root.rglob('*')):
   if any(part.startswith('.') for part in f.relative_to(root).parts):continue
   if not f.is_file() or '__pycache__' in f.parts or f.name.startswith('.'):continue
   r=f.relative_to(root);s=str(r)
   if name=='V1-first-leg':
    if not (s in ['FIRST-LEG.md','HARDWARE.md','models/FR-leg.step','review/leg.png','review/A1-leg-FR-plus-gauge.png','review/A2-leg-FR-only.png'] or s.startswith(('P2S-PLA/First-leg/','P2S-PLA/Individual/','prints/0','models/0')) and 'mirror' not in s): continue
   z.write(f,s)
 with ZipFile(target) as z:
  assert z.testzip()==None
  for f in z.namelist():
   if f.endswith('.md'):
    for ref in re.findall(r'\]\(([^)]+)\)',z.read(f).decode()):
     if not ref.startswith('https:'):assert ref in z.namelist() or any(t.startswith(ref+'/') for t in z.namelist()),(f,ref)
  print(target.name,len(z.namelist()),target.stat().st_size)
