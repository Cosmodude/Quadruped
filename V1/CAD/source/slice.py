"""Native Bambu Studio. Local slicing only, no printer I/O."""
from pathlib import Path
import json, tempfile, subprocess, re, shutil, zipfile, hashlib, sys
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[2]
APP=Path('/Applications/BambuStudio.app/Contents')
BBL=APP/'Resources/profiles/BBL'
BIN=APP/'MacOS/BambuStudio'
cfg={'machine':'Bambu Lab P2S 0.4 nozzle','filament':'Bambu PLA Basic @BBL P2S','process':'0.20mm Standard @BBL P2S'}
def profile(k,n):
 d=json.loads((BBL/k/(n+'.json')).read_text())
 root=profile(k,d['inherits']) if 'inherits' in d else {}
 for ref in d.get('include',[]):root.update(profile(k,ref))
 root.update(d)
 for item in ['include','inherits']:root.pop(item,None)
 return root
settings={k:profile(k,n) for k,n in cfg.items()}
model=json.loads((BBL/'machine/Bambu Lab P2S.json').read_text())['model_id']
settings['process'].update(wall_loops='4',top_shell_layers='5',bottom_shell_layers='5',sparse_infill_density='35%',sparse_infill_pattern='gyroid',enable_support='0',brim_type='outer_only',brim_width='6',brim_object_gap='0.1',initial_layer_speed=['20']*3,initial_layer_infill_speed=['25']*3,outer_wall_speed=['65']*3,inner_wall_speed=['90']*3,enable_prime_tower='0',curr_bed_type='Textured PEI Plate')
settings['filament']['slow_down_layer_time']=['8']

def go(d,args,out):
 proc=subprocess.run([str(BIN),'--outputdir',str(d),'--export-3mf',out,*args],cwd=d,capture_output=True,text=True,timeout=160)
 (d/(out+'.log')).write_text(proc.stdout+proc.stderr)
 if proc.returncode or not (d/out).exists():raise RuntimeError((proc.stdout+proc.stderr)[-1200:])
def spread(d,centres):
 # Replace only XY placement and in-plane rotation, preserving mesh and Z.
 with zipfile.ZipFile(d/'project.3mf') as src, zipfile.ZipFile(d/'placed.3mf','w') as dst:
  ids={obj.get('id'):int(obj.find("metadata[@key='name']").get('value')[:2])-1
       for obj in ET.fromstring(src.read('Metadata/model_settings.config')).findall('object')}
  assert sorted(ids.values())==list(range(len(centres)))
  def place(match):
   x,y,turn=centres[ids[match[2]]]
   rot='0 1 0 -1 0 0 0 0 1' if turn else '1 0 0 0 1 0 0 0 1'
   return match[1]+f'{rot} {x} {y} '+match[3].split()[-1]
  for item in src.infolist():
   if item.filename.endswith(".png"):continue  # Force Studio to render the new placement.
   data=src.read(item)
   if item.filename=='3D/3dmodel.model':
    xml,count=re.subn(r'(<item objectid="(\d+)"[^>]*transform=")([^"]+)',place,data.decode())
    assert count==len(centres)
    data=xml.encode()
   dst.writestr(item,data)
 go(d,['--orient','0','--arrange','0','placed.3mf'],'project.3mf')

def job(label,names,centres,output):
 print(label,flush=True)
 d=P.parent/'.temp'/label;d.mkdir(exist_ok=True,parents=True)
 for k,c in settings.items():(d/(k+'.json')).write_text(json.dumps(c))
 files=[]
 for i,name in enumerate(names):
  f=f'{i+1:02d}_'+name+'.stl';files.append(f)
  shutil.copyfile(P/'STL'/(name+'.stl'),d/f)
 go(d,['--load-settings','machine.json;process.json','--load-filaments','filament.json','--orient','0','--arrange','1','--ensure-on-bed',*files],'project.3mf')
 if centres:spread(d,centres)
 go(d,['--orient','0','--arrange','0','--slice','0','project.3mf'],'sliced.gcode.3mf')
 result=json.loads((d/'result.json').read_text());plate,=result['sliced_plates']
 print('warnings:',plate['warning_message'],flush=True)
 assert result['return_code']==0 and not plate['warning_message'] and plate['filament_change_times']==0 and len(plate['objects'])==len(files)
 dest=output
 editor=dest/'Editable';editor.mkdir(exist_ok=True,parents=True)
 filename=label+'_P2S_PLA'
 with zipfile.ZipFile(d/'sliced.gcode.3mf') as z,zipfile.ZipFile(dest/(filename+'.gcode.3mf'),'w') as new:
  for item in z.infolist():
   data=z.read(item.filename)
   if item.filename=='Metadata/slice_info.config':
    data=data.replace(b'key="printer_model_id" value=""',f'key="printer_model_id" value="{model}"'.encode())
   new.writestr(item,data)
 shutil.copyfile(d/'project.3mf',editor/(filename+'.3mf'))
 with zipfile.ZipFile(dest/(filename+'.gcode.3mf')) as z:
  assert z.testzip() is None
  conf=json.loads(z.read('Metadata/project_settings.config'))
  for k,v in dict(printer_settings_id=cfg['machine'],nozzle_diameter=['0.4'],nozzle_volume_type=['Standard'],curr_bed_type='Textured PEI Plate',filament_settings_id=[cfg['filament']],filament_type=['PLA'],layer_height='0.2',wall_loops='4',sparse_infill_density='35%',sparse_infill_pattern='gyroid',enable_support='0').items():assert conf[k]==v,(k,conf[k])
  p=ET.fromstring(z.read('Metadata/slice_info.config')).find('plate')
  m={e.get('key'):e.get('value') for e in p.findall('metadata')}
  assert m['outside']=='false' and m['printer_model_id']==model and m['support_used']=='false'
  assert sorted(e.get('name') for e in p.findall('object'))==sorted(files)
  f=z.read('Metadata/plate_1.gcode')
  assert f==(d/'plate_1.gcode').read_bytes() and hashlib.md5(f).hexdigest()==z.read('Metadata/plate_1.gcode.md5').decode().strip().lower()
  heights=list(map(float,re.findall(rb'^; Z_HEIGHT: ([.0-9]+)',f,re.M)))
  assert heights[0]==.2 and b'; FEATURE: Support' not in f and b'M140 S0' in f and b'M104 S0' in f
  a,b,c,e=json.loads(z.read('Metadata/plate_1.json'))['bbox_all']
  assert min(a,b)>2 and max(c,e)<254
  (output/(label+'.png')).write_bytes(z.read('Metadata/plate_1.png'))
  out=dict(name=label,seconds=int(m['prediction']),grams=float(m['weight']),layers=len(heights),height=max(heights),parts=names)
  print(out,flush=True)
  (d/'verified.json').write_text(json.dumps(out))
  return out
fr=['01-fork','02-thigh','03-shin'];fl=['01-fork-mirror','02-thigh-mirror','03-shin']

if __name__=='__main__':
 # Allow reprinting a single mesh without creating extra plates in the repository.
 from argparse import ArgumentParser
 parser=ArgumentParser(description='Slice a single V1 part with the current P2S settings.')
 parser.add_argument('part',choices=sorted(f.stem for f in (P/'STL').glob('*.stl')))
 name=parser.parse_args().part
 job('Single-'+name,[name],[(128,128,0)],P.parent/'.temp'/'Individual')
