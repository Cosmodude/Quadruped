"""Produce the two AA plates. Each body and leg component appears exactly once."""
from slice import P, job, settings, fr, fl
from itertools import combinations
from math import hypot
from collections import Counter
import json, zipfile, hashlib, re

out = P/'Printing'/'AA-full'
plans = [
    ('01_AA-body', ['10-deck','12-guard','15-AA-rail','16-AA-drawer'],
     [(73,64,0),(77,189,0),(201,181,1),(203,59,0)]),
    ('02_Four-legs', fr+fl+fl+fr,
     [(x,y,turn) for y in (35,97,159,221) for x,turn in [(226,0),(146,1),(49,1)]])
]
settings['process'].update(brim_type='outer_only',brim_width='6',brim_object_gap='0.1',
    initial_layer_speed=['20']*3,initial_layer_infill_speed=['25']*3,
    outer_wall_speed=['65']*3,inner_wall_speed=['90']*3)
settings['filament']['slow_down_layer_time']=['8']

def clearance(a,b):
    return hypot(max(0,a[0]-b[2],b[0]-a[2]),max(0,a[1]-b[3],b[1]-a[3]))

def check(label,names,centres):
    path=out/(label+'_P2S_PLA.gcode.3mf')
    with zipfile.ZipFile(path) as z:
        boxes=json.loads(z.read('Metadata/plate_1.json'))['bbox_objects']
        assert len(boxes)==len(centres)
        for obj in boxes:
            x,y,_=centres[int(obj['name'][:2])-1]
            l,b,r,t=obj['bbox']
            assert abs((l+r)/2-x)<1 and abs((b+t)/2-y)<1,(obj,x,y)
        gap=min(clearance(a['bbox'],b['bbox']) for a,b in combinations(boxes,2))
        print('Minimum first layer gap',gap,flush=True)
        assert gap>12,gap
        g=z.read('Metadata/plate_1.gcode')
        assert b'M190 S55' in g and b'M109 S220' in g
        log=(P.parent/'.temp'/label/'sliced.gcode.3mf.log').read_text()
        for line in log.splitlines():
            if '[error]' in line:
                assert 'Invalid T command (T65535)' in line, line
        assert b'M620 S65535\nT65535\nG150.1 F8000\nM621 S65535' in g.split(b'; MACHINE_END_GCODE_START')[1]
        conf=json.loads(z.read('Metadata/project_settings.config'))
        for k in ('machine_start_gcode','machine_end_gcode','layer_change_gcode','change_filament_gcode'):
            assert conf[k]==settings['machine'][k]
        for k in ('brim_type','brim_width','brim_object_gap','initial_layer_speed','initial_layer_infill_speed'):
            assert conf[k]==settings['process'][k]
        first=g.split(b'; CHANGE_LAYER')[1]
        groups=first.split(b'; start printing object, unique label id: ')[1:]
        assert len(groups)==len(names)
        found=set()
        for group in groups:
            body=group.split(b'; stop printing object')[0]
            assert b'; FEATURE: Brim' in body and b'; FEATURE: Outer wall' in body
            xy=[(float(x),float(y)) for x,y in re.findall(rb'^G1 X([.0-9]+) Y([.0-9]+).*? E[.0-9]+',body,re.M)]
            assert xy
            ids=[i for i,o in enumerate(boxes) for l,b,r,t in [o['bbox']]
                 if all(l-.1<=x<=r+.1 and b-.1<=y<=t+.1 for x,y in xy)]
            assert len(ids)==1, ids
            found.update(ids)
        assert len(found)==len(boxes)
        for i,name in enumerate(names,1):
            assert (P.parent/'.temp'/label/f'{i:02d}_{name}.stl').read_bytes()==(P/'STL'/(name+'.stl')).read_bytes()
        return dict(plate=label,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                    objects_with_brim=len(found),stock_machine_code=True,source_match=True,
                    min_box_gap_mm=round(gap,2))

if __name__=='__main__':
    results=[]
    checks=[]
    for label,names,centres in plans:
        results.append(job(label,names,centres,out))
        checks.append(check(label,names,centres))
    assert Counter(n for row in results for n in row['parts'])==Counter({
        '01-fork':2,'01-fork-mirror':2,'02-thigh':2,'02-thigh-mirror':2,'03-shin':4,
        '10-deck':1,'12-guard':1,'15-AA-rail':1,'16-AA-drawer':1})
    for name,rows in [('jobs',results),('preflight',checks)]:
        (out/(name+'.json')).write_text(json.dumps(rows,indent=2)+'\n')
