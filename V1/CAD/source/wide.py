"""Rebuild the two full-robot plates with explicit clearances."""
from slice import P, jobs, job, settings
from itertools import combinations
from math import hypot
import json, zipfile, hashlib

out=P/'Printing/Legacy/Original-full'
# Each tuple is the centre in mm and a quarter turn flag, in STL order.
plans=[
 ('01_Body_first_leg_and_gauge','D3-leg-body-gauge',
  [(132,36,0),(204,121,0),(210,36,1),(204,210,0),(82,201,0),(54,36,0),(82,112,0)]),
 ('02_Three_remaining_legs','B2-remaining-three',
  [(x,y,0) for x in (48,128,208) for y in (30,198,99)])]

def clearance(a,b):
 return hypot(max(0,a[0]-b[2],b[0]-a[2]),max(0,a[1]-b[3],b[1]-a[3]))

results=[]
checks=[]
for label,key,centres in plans:
 row=job(label,jobs[key],centres,out)
 path=out/(label+'_P2S_PLA.gcode.3mf')
 with zipfile.ZipFile(path) as z:
  boxes=json.loads(z.read('Metadata/plate_1.json'))['bbox_objects']
  assert len(boxes)==len(centres)
  for obj in boxes:
   x,y,_=centres[int(obj['name'][:2])-1]
   l,b,r,t=obj['bbox']
   assert abs((l+r)/2-x)<1 and abs((b+t)/2-y)<1, (obj,x,y)
  gap=min(clearance(a['bbox'],b['bbox']) for a,b in combinations(boxes,2))
  assert gap>22, gap
  g=z.read('Metadata/plate_1.gcode')
  assert b'M190 S55' in g and b'M109 S220' in g
  conf=json.loads(z.read('Metadata/project_settings.config'))
  for k in ('machine_start_gcode','machine_end_gcode','layer_change_gcode','change_filament_gcode'):
   assert conf[k]==settings['machine'][k]
  d=P.parent/'.temp'/label
  for i,name in enumerate(jobs[key],1):
   assert (d/f'{i:02d}_{name}.stl').read_bytes()==(P/'STL'/(name+'.stl')).read_bytes()
  print('minimum box gap',gap,flush=True)
  checks.append(dict(plate=label,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                     stock_machine_code=True,source_match=True,min_box_gap_mm=round(gap,2)))
 results.append(row)
(out/'jobs.json').write_text(json.dumps(results,indent=2))
(out/'preflight.json').write_text(json.dumps(checks,indent=2))
