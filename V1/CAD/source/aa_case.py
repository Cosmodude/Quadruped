"""Four-AA conversion for V1. All dimensions in mm, +Y up, +X forward."""
import json
import cadquery as cq
import trimesh
import robot as v

OUT = v.P / 'Assembly/AA'
OUT.mkdir(exist_ok=True,parents=True)
# DeviceMart 12784583. Replace with measurements including spring ends.
L, W, H = 64., 58., 16.
SIDE, VERTICAL = .8, 1.6
POST_X, POST_Z = 37.5, 10.5
MATE, SEAT, CEILING = -4., -6.6, -9.4
FLOOR = CEILING - H - VERTICAL
BASE = FLOOR - 2.6
INNER_X, INNER_Z = L/2+SIDE, W/2+SIDE
A, B = '13-AA-bridge', '14-AA-tray'
BRIDGE, TRAY, PACK = '#167d82', '#efa446', '#323f50'


def bridge():
    # Deck side flat on the bed. Open screw recesses face the battery.
    a = v.pad(0, 0, CEILING, 83, 31.6, MATE-CEILING, 4)
    for i, j in v.corners:
        x, z = 20*i, 12.5*j
        a = a.cut(v.post(x,z,CEILING-1,1.24,8))
        a = a.cut(v.post(x,z,CEILING-1,2.62,SEAT-CEILING+1))
        x, z = POST_X*i, POST_Z*j
        a = a.fuse(v.pad(x,z,FLOOR,7.6,8,CEILING-FLOOR+.4,2.1))
        a = a.cut(v.post(x,z,FLOOR-1,.75,8))
    # Retain continuous longitudinal beams and a crossbar over the cells.
    for x in (-26.5,-10,10,26.5):
        a = a.cut(v.pad(x,0,CEILING-1,9 if abs(x)>20 else 11,16,8,3))
    return a.clean()


def tray():
    a = v.pad(0,0,BASE,2*INNER_X+4,2*INNER_Z+4,FLOOR-BASE,5)
    for i,j in v.corners:
        x,z = i*POST_X,j*POST_Z
        a = a.fuse(v.pad(i*35,z,BASE,13,9,FLOOR-BASE,2.6))
        a = a.cut(v.post(x,z,BASE-1,1.24,5))
        # Interrupted rim leaves an open corner for either wire exit.
        a = a.fuse(v.pad(i*(INNER_X+1),j*19.5,FLOOR,2,7.5,4.4,.8))
        a = a.fuse(v.pad(i*16,j*(INNER_Z+1),FLOOR,18,2,4.4,.8))
    for i in (-1,1):
        a = a.fuse(v.pad(i*(INNER_X+1),0,FLOOR,2,9,4.4,.8))
        a = a.fuse(v.pad(0,i*(INNER_Z+1),FLOOR,7,2,4.4,.8))
    for i in range(-2,3):
        for j in (-1,1):
            a = a.cut(v.pad(11.5*i,j*13,BASE-1,7,19,5,3.3))
    return a.clean()


def bbox(a):
    b = a.BoundingBox()
    return [(b.xmin,b.xmax),(b.ymin,b.ymax),(b.zmin,b.zmax)]


def overlap(a,b):
    return all(min(y,v)-max(x,u)>1e-5 for (x,y),(u,v) in zip(a,b))


def main():
    v.init()
    original = {k:a for k,a in v.solids.items() if not k.startswith('tray')
                and k not in ('battery','pad','topPad','xt30','becTape','regulator')}
    # Values are (CAD solid, colour, installation step).
    mount = {A:(bridge(),BRIDGE,1), B:(tray(),TRAY,4),
             'AA-holder-envelope':(v.pad(0,0,FLOOR,L,W,H,.6),PACK,3)}
    for n,(i,j) in enumerate(v.corners,1):
        mount['deck-fastener-'+str(n)] = (v.top_screw(i*20,j*12.5,SEAT,True),'#b8c8d2',2)
        mount['tray-fastener-'+str(n)] = (v.top_screw(i*POST_X,j*POST_Z,BASE,True),'#b8c8d2',5)
    bb = {n:bbox(a) for n,a in original.items()}
    exported = {}
    for name,turn in [(A,-90),(B,90)]:
        shape = mount[name][0]
        assert shape.isValid() and len(shape.Solids())==1
        flat = v.printer(shape,turn)
        stl = v.P/'STL'/(name+'.stl')
        flat.exportStl(str(stl),tolerance=.012,angularTolerance=.1)
        tri = trimesh.load_mesh(stl)
        assert tri.is_volume and tri.body_count==1 and abs(tri.bounds[0,2])<.001
        assert abs(tri.volume-shape.Volume())/shape.Volume()<.002
        exported[name] = tri.extents.round(3).tolist()
        file = (v.P/'CAD/STEP')/(name+'.step')
        cq.exporters.export(shape,str(file))
        assert cq.importers.importStep(str(file)).val().isValid()
    print('Verified solids',exported,flush=True)

    # Check insertion with swept bounding boxes. Resolve potential
    # contacts against actual solids at final fit and every 0.5 mm of approach.
    def check(n,a,others,travel=0):
        bounds = bbox(a)
        for m,b in others.items():
            swept = bounds.copy()
            swept[1] = (bounds[1][0]-travel,bounds[1][1])
            if not overlap(swept,bb[m]): continue
            # All fasteners are straight and the thread is a pilot-size cylinder.
            for s in range(int(2*travel)+1):
                dy = -.5*s
                shifted = bounds.copy()
                shifted[1] = tuple(y+dy for y in bounds[1])
                if not overlap(shifted,bb[m]): continue
                vol = sum(q.Volume() for q in a.translate((0,dy,0)).intersect(b).Solids())
                assert vol<1e-4,(n,m,dy,vol)
    installed = original.copy()
    for n,(a,c,step) in sorted(mount.items(),key=lambda pair:pair[1][2]):
        check(n,a,installed,40)
        bb[n] = bbox(a)
        if step in (2,5):
            x,y,z = bb[n]
            driver = v.post(sum(x)/2,sum(z)/2,y[0]-45.02,2.3,45)
            check('driver-'+n,driver,installed)
        installed[n] = a
    print('Seating and driver clearance OK',flush=True)
    # All legs are reflected copies. The lateral plane separates the complete
    # mount from moving links, including the vertical insertion paths.
    outside = max(max(abs(z) for z in bb[n][2]) for n in mount)
    near = 1e6
    for h in range(12,33,2):
        for k in range(-56,-31,2):
            for g,a,_ in v.parts.values():
                if g: near = min(near,bbox(v.corner(v.pose(a,g,h,k),1,1))[2][0])
    assert near-outside>3
    asm = cq.Assembly(name='V1-AA')
    viewer = {}
    for n,a in installed.items():
        if n in mount:
            _,c,step = mount[n]
        else:
            c,step = v.library[v.instances[n]['key']][1],0
        asm.add(a,name=n,color=cq.Color(*[int(c[j:j+2],16)/255 for j in (1,3,5)]))
        if n in mount or n=='deck':
            viewer[n] = dict(**v.mesh(a),color=c,step=step)
    path = v.P/'CAD/STEP/Quadruped-V1-AA.step'
    asm.export(str(path))
    assert len(cq.importers.importStep(str(path)).solids().vals())==len(installed)
    summary = dict(print_mm=exported,holder_mm=[L,W,H],inside_mm=[2*INNER_X,2*INNER_Z,CEILING-FLOOR],
                   neutral_ground_mm=round(min(bb[n][1][0] for n in mount)-min(b[1][0] for b in bb.values()),2),
                   sampled_poses=143,lateral_gap_mm=round(near-outside,2),driver_diam_mm=4.6,
                   step_solids=len(installed),insertion_increment_mm=.5)
    print(summary)
    (OUT/'fit.json').write_text(json.dumps(summary,indent=2)+'\n')
    (v.P.parent/'.temp').mkdir(exist_ok=True)
    (v.P.parent/'.temp'/'aa-mesh.json').write_text(json.dumps(viewer,separators=(',',':')))


if __name__=='__main__':
    main()
