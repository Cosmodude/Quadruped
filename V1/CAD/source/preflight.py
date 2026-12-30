from slice import *
seq='M620 S65535\nT65535\nG150.1 F8000\nM621 S65535'
assert seq in settings['machine']['machine_end_gcode']
rows=[]
for jobdir in (P/'Printing/Legacy/Alternatives').glob('*/*.gcode.3mf'):
 name=jobdir.name.split('_P2S_PLA')[0]
 with zipfile.ZipFile(jobdir) as z:
  g=z.read('Metadata/plate_1.gcode').decode()
  s=json.loads(z.read('Metadata/project_settings.config'))
  assert seq in g.split('; MACHINE_END_GCODE_START')[1] and re.findall(r'^T[0-9]+',g,re.M)==['T65535']
  assert 'M190 S55' in g and 'M109 S220' in g
  for key in ('machine_start_gcode','machine_end_gcode','layer_change_gcode','change_filament_gcode'):
   assert s[key]==settings['machine'][key],key
  log=(P.parent/'.temp'/name/'sliced.gcode.3mf.log').read_text()
  assert all('Invalid T command (T65535)' in line for line in log.splitlines() if line.strip()),log[:80]
  for part in set(jobs[name]):
   assert (P/'STL'/(part+'.stl')).read_bytes()==next((P.parent/'.temp'/name).glob('??_'+part+'.stl')).read_bytes()
  rows.append(dict(plate=name,sha256=hashlib.sha256(jobdir.read_bytes()).hexdigest(),stock_machine_code=True,source_match=True))
assert len(rows)==len(jobs)
(P/'Assembly/review/preflight.json').write_text(json.dumps(rows,indent=2))
print('Verified plates',len(rows))
