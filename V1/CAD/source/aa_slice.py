"""Slice three separate objects on one plate with the P2S fork retry settings."""
from itertools import combinations
from math import hypot
import hashlib, json, re, zipfile
from slice import job, settings, P


def main():
    dest = P/'Printing/Legacy/AA-screw'
    label = 'AA-case-and-01-fork'
    names = ['13-AA-bridge','14-AA-tray','01-fork']
    centers = [(85,182,0),(85,83,0),(195,128,0)]
    settings['process'].update(brim_type='outer_only', brim_width='6', brim_object_gap='0.1',
                               initial_layer_speed=['20']*3, initial_layer_infill_speed=['25']*3,
                               outer_wall_speed=['65']*3, inner_wall_speed=['90']*3)
    settings['filament']['slow_down_layer_time'] = ['8']
    summary = job(label,names,centers,dest)
    path = dest/(label+'_P2S_PLA.gcode.3mf')
    with zipfile.ZipFile(path) as z:
        config = json.loads(z.read('Metadata/project_settings.config'))
        for k in ['machine_start_gcode','machine_end_gcode','layer_change_gcode','change_filament_gcode']:
            assert config[k]==settings['machine'][k]
        for key,val in [('brim_type','outer_only'),('brim_width','6'),('brim_object_gap','0.1')]:
            assert config[key]==val
        g = z.read('Metadata/plate_1.gcode')
        assert b'M190 S55' in g and b'M109 S220' in g
        boxes = json.loads(z.read('Metadata/plate_1.json'))['bbox_objects']
        assert len(boxes)==3
        first = g.split(b'; CHANGE_LAYER')[1]
        xy = []
        for run in first.split(b'; FEATURE: Brim')[1:]:
            xy.extend((float(x),float(y)) for x,y in re.findall(
                rb'^G1 X([.0-9]+) Y([.0-9]+) E[.0-9]+',run.split(b'; FEATURE:')[0],re.M))
        for box in boxes:
            a,b,c,d=box['bbox']
            i=int(box['name'][:2])-1
            x,y,_=centers[i]
            assert abs((a+c)/2-x)<1 and abs((b+d)/2-y)<1
            assert any(a-8<px<c+8 and b-8<py<d+8 for px,py in xy),box
            staged=P.parent/'.temp'/label/box['name']
            assert staged.read_bytes()==(P/'STL'/(names[i]+'.stl')).read_bytes()
        gap = min(hypot(max(0,a[0]-b[2],b[0]-a[2]),max(0,a[1]-b[3],b[1]-a[3]))
                  for a,b in combinations([o['bbox'] for o in boxes],2))
        assert gap>30
    summary.update(minimum_first_layer_box_gap_mm=round(gap,2),brim_width_mm=6,
                   brim_extrusion_checked=True,stock_machine_scripts=True,
                   sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    print(summary)
    (dest/'verified.json').write_text(json.dumps(summary,indent=2)+'\n')


if __name__=='__main__':
    main()
