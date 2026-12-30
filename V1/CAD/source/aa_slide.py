"""V1 rear-loading AA cartridge. X toward nose, Y up, Z to right, mm."""
import json
import cadquery as cq
import trimesh
import robot as v
# Flat four-AA holder, millimetres.
L, W, H = 64., 58., 16.
MATE, SEAT, CEILING = -4., -6.6, -9.4

def bbox(a):
    b = a.BoundingBox()
    return [(b.xmin,b.xmax),(b.ymin,b.ymax),(b.zmin,b.zmax)]


def overlap(a,b):
    return all(min(y,v)-max(x,u)>1e-5 for (x,y),(u,v) in zip(a,b))

OUT = v.P/'Assembly/AA-slide'
OUT.mkdir(exist_ok=True,parents=True)
RAIL, SLED = '15-AA-rail', '16-AA-drawer'
FLOOR = -27.2
BOTTOM = -30.4
ROOT, PRESS, STROKE = -6., -60., 5.6
RELEASE = .45  # lift drawer off its two 45-degree seating faces
PULL = 110.
TOOTH, LUG = -45., -44.45
TIP_Y, LUG_Y = -9.2, -7.1
EDGE, TRACK, OUTER = 31.1, 31.6, 33.9
HALF_RUN = 19.5
END = 34.6
STOP = 35.0
INNER_X, INNER_Z = L/2+.8, W/2+.7


def along_x(x0,x1,zy):
    """Extrude a section specified as (half-width coordinate, height)."""
    return cq.Workplane('YZ',origin=(x0,0,0)).polyline([(y,z) for z,y in zy]).close().extrude(x1-x0).val()


def rail():
    # Print deck side down. All lips grow at 45 degrees, without supports.
    a = v.pad(0,0,CEILING,41,OUTER*2,MATE-CEILING,1)
    a = a.fuse(v.pad(7.5,0,CEILING,65,31.8,MATE-CEILING,2.5))
    # Window beside the flexure and lightening slots beside each guide.
    a = a.cut(v.pad(ROOT-21,0,-12,42,16.8,11))
    for i,j in v.corners:
        x,z = 20*i,12.5*j
        a = a.cut(v.post(x,z,-11,1.24,9))
        a = a.cut(v.post(x,z,-11,2.62,SEAT+11))
        a = a.cut(v.pad(i*9.4,j*23.5,-11,13.5,10,9,2.5))
    for j in (-1,1):
        section = [(TRACK,-9),(OUTER,-9),(OUTER,-33.6),(26.9,-33.6),
                   (26.9,-31.8),(TRACK,-27.1)]
        a = a.fuse(along_x(-HALF_RUN,HALF_RUN,[(j*z,y) for z,y in section]))
    # Front cross stop and a window to reduce mass.
    a = a.fuse(v.pad(STOP+2,0,-23,4,23,14,.9))
    a = a.cut(v.pad(20,0,-11,22,13,9,2.7))
    a = a.cut(v.pad(1,0,-11,7,20,9,2.7))
    return a.clean()


def tongue():
    # Flat 1.8 mm beam, with rounded shoulders and a thick ribbed finger pad.
    p = (cq.Workplane('XY',origin=(0,0,-5.8)).moveTo(ROOT,7.6)
         .radiusArc((ROOT-2,5.6),2).lineTo(-61,5.6)
         .lineTo(-61,-5.6).lineTo(ROOT-2,-5.6)
         .radiusArc((ROOT,-7.6),2).close().extrude(1.8).val())
    a = v.flat(p)
    # Relieve the underside of the beam root with a 2 mm inside radius.
    relief=(cq.Workplane('XY',origin=(0,0,-5)).moveTo(ROOT,-5.6)
            .lineTo(ROOT-2,-5.6).lineTo(ROOT-2,-5.8)
            .radiusArc((ROOT,-7.8),2).close().extrude(10).val())
    a=a.fuse(relief)
    # The sloping approach is on the rear side, the holding face is vertical.
    tooth = (cq.Workplane('XY',origin=(0,0,-5.5))
             .polyline([(-52,-5.6),(-47.5,TIP_Y),(TOOTH,TIP_Y),(TOOTH,-5.6)])
             .close().extrude(11).val())
    # Offset the pad so the fingertip clears the lug. The lug can slide
    # under the thin centre section after it has passed the tooth.
    a = a.fuse(tooth).fuse(v.pad(-61,7.5,-5.8,14,27,1.8,2.5))
    a = a.fuse(v.pad(-61,15,-7.6,14,12,2.8,2.5))
    for x in [-65,-62,-59,-56]:
        a = a.fuse(v.pad(x,15,-8.4,1.2,9,1,.45))
    return a.clean()


def drawer():
    # Chamfered skids seat against the guides under gravity.
    a = along_x(-END,END,[(-28.3,BOTTOM),(28.3,BOTTOM),(EDGE,-27.6),
                           (EDGE,FLOOR),(-EDGE,FLOOR),(-EDGE,-27.6)])
    for j in (-1,1):
        a = a.fuse(v.pad(0,j*(INNER_Z+EDGE)/2,FLOOR,57,EDGE-INNER_Z,7,.55))
        for i in (-1,1):
            a = a.fuse(v.pad(i*(INNER_X+END)/2,j*18.8,FLOOR,END-INNER_X,12,8,.7))
    a = a.fuse(v.pad(33.7,0,FLOOR,1.8,20,9,.8))
    # Rear grip. The upright lug passes under the lifted latch.
    a = a.fuse(v.pad(-38,0,BOTTOM,12.9,16,FLOOR-BOTTOM,2.4))
    a = a.fuse(v.pad(-38.625,0,FLOOR,11.65,14,7,1.1))
    a = a.fuse(v.pad(LUG+2.1,0,FLOOR,4.2,13,LUG_Y-FLOOR,.65))
    for j in (-1,1):
        # Side ribs brace the finger lug against pulling loads.
        rib = cq.Workplane('XY',origin=(0,0,j*4.5-1)).polyline(
            [(-41,-12),(-33.4,-21),(-41,-21)]).close().extrude(2).val()
        a = a.fuse(rib)
    for x in [-42,-39,-36]:
        a = a.cut(v.pad(x,0,BOTTOM-.1,1.45,10,.8,.55))
    for i in range(-2,3):
        for j in (-1,1):
            a = a.cut(v.pad(11.6*i,j*13,BOTTOM-1,7.4,19,6,3.5))
    return a.clean()


def displacement(x):
    # First-order cantilever displacement under a finger at PRESS.
    r=max(0,(ROOT-x)/(ROOT-PRESS))
    return STROKE*(r*r*(3-r)/2 if r<1 else 1+1.5*(r-1))


def save(n,a,turn):
    assert a.isValid() and len(a.Solids())==1,n
    flat=v.printer(a,turn)
    path=v.P/'STL'/(n+'.stl')
    flat.exportStl(str(path),tolerance=.012,angularTolerance=.10)
    tri=trimesh.load_mesh(path)
    assert tri.is_volume and tri.body_count==1 and abs(tri.bounds[0,2])<.001
    assert abs(tri.volume-a.Volume())/a.Volume()<.002
    file=(v.P/'CAD/STEP')/(n+'.step')
    cq.exporters.export(a,str(file))
    assert cq.importers.importStep(str(file)).val().isValid()
    return tri.extents.round(3).tolist()


def volume(a,b):
    return sum(s.Volume() for s in a.intersect(b).Solids())


def components():
    guide, spring, sled = rail(), tongue(), drawer()
    fixed = guide.fuse(spring).clean()
    pack = v.pad(0,0,FLOOR,L,W,H,.5)
    mount = {RAIL:(fixed,'#167d82',1), SLED:(sled,'#efa446',3),
             'AA-holder-envelope':(pack,'#323f50',4)}
    for n,(i,j) in enumerate(v.corners,1):
        mount['deck-fastener-'+str(n)] = (v.top_screw(i*20,j*12.5,SEAT,True),'#b8c8d2',2)
    return mount, guide, spring


def main():
    v.init(with_cartridge=False)
    original = v.solids.copy()
    mount, guide, spring = components()
    fixed, sled, pack = (mount[key][0] for key in (RAIL, SLED, 'AA-holder-envelope'))
    exported={RAIL: save(RAIL,fixed,-90),SLED: save(SLED,sled,90)}
    print('Verified solids',exported,flush=True)
    bb={k:bbox(a) for k,a in original.items()}
    def clear(n,a,others):
        bounds=bbox(a)
        for m,b in others.items():
            if overlap(bounds,bb[m] if m in bb else bbox(b)):
                interference=volume(a,b)
                assert interference<1e-4,(n,m,interference)
    installed=original.copy()
    for n,(a,c,step) in sorted(mount.items(),key=lambda pair:pair[1][2]):
        bb[n]=bbox(a)
        clear(n,a,installed)
        if step<=2:
            for dy in range(1,81):
                clear(n,a.translate((0,-dy*.5,0)),installed)
        if step==2:
            x,y,z=bb[n]
            clear('driver-'+n,v.post(sum(x)/2,sum(z)/2,y[0]-45.02,2.3,45),installed)
        installed[n]=a
    print('Seating and driver clearance OK',flush=True)
    # Swept sections bound the whole drawer translation, including the lug.
    # Extend the section to cover both the rear grip and the rest of the floor.
    obstacles={**original,'guide':guide,**{k:a for k,a in installed.items() if k.startswith('deck-fastener')}}
    for lift in [0,RELEASE]:
        section=along_x(LUG-PULL,END,[(-28.3,BOTTOM),(28.3,BOTTOM),
                  (EDGE,-27.6),(EDGE,-10.9),(-EDGE,-10.9),(-EDGE,-27.6)])
        clear('sliding drawer and holder',section.translate((0,lift,0)),obstacles)
        clear('raised lug',v.pad(LUG+2.1-PULL/2,0,-20+lift,4.2+PULL,14,20+LUG_Y),obstacles)
        # 4 x 3 wire passage, above the rear rim and beside the latch.
        lead=v.pad(-55,-18,-17,46,4,3)
        clear('lead in drawer',lead,{'drawer':sled,'holder':pack})
        clear('lead sweep',v.pad(-55-PULL/2,-18,-17+lift,46+PULL,4,3),obstacles)
        clear('plug sweep',v.pad(-82-PULL/2,-18,-19.5+lift,24+PULL,8,8),obstacles)
    # Raise the holder out after the drawer is fully removed.
    clear('load holder',v.pad(-PULL,0,FLOOR,L,W,H+35),
          {**obstacles,'spring':spring,'outside':sled.translate((-PULL,0,0))})
    clear('spring travel',v.pad(-37,0,TIP_Y,62,15.2,MATE+displacement(-68)-TIP_Y),obstacles)
    assert volume(spring,sled.translate((-1.5,0,0)))>1
    assert volume(guide,sled.translate((1,0,0)))>1
    # Park 14 mm short for the press. Clear the lug, release and take
    # the finger away before moving the rest of the drawer past the tab.
    clear('wing travel',v.pad(-61,7.5,TIP_Y,14,27,MATE+displacement(-68)-TIP_Y),obstacles)
    clear('finger access',v.pad(-61,16,-38,15,15,36),
          {**obstacles,'rear lug':v.pad(LUG+2.1-7,0,FLOOR,4.2+14,13,LUG_Y-FLOOR),
           'end wall':v.pad(-END-7,0,BOTTOM,14,59,-10.75-BOTTOM)})
    clear('released lug sweep',v.pad(LUG+2.1-(14+PULL)/2,0,-20,
          4.2+PULL-14,14,20+LUG_Y+RELEASE),{'relaxed latch':spring})
    assert TIP_Y > FLOOR+H+RELEASE
    # Lowest tooth, grip ribs and beam over the lug during insertion.
    free=min(TIP_Y+displacement(TOOTH),-8.4+displacement(-54),-5.8)-LUG_Y-RELEASE
    assert free>.5
    print('Slide and latch checks OK',free,flush=True)
    # All legs are reflected copies. The lateral plane separates the complete
    # mount from moving links, including the vertical insertion paths.
    outside = max(max(abs(z) for z in bb[n][2]) for n in mount)
    near = 1e6
    for h in range(12,33,2):
        for k in range(-56,-31,2):
            for g,a,_ in v.parts.values():
                if g: near = min(near,bbox(v.corner(v.pose(a,g,h,k),1,1))[2][0])
    assert near-outside>1
    asm = cq.Assembly(name='V1-AA-slide')
    viewer = {}
    for n,a in installed.items():
        if n in mount:
            _,c,step = mount[n]
        else:
            c,step = v.library[v.instances[n]['key']][1],0
        asm.add(a,name=n,color=cq.Color(*[int(c[j:j+2],16)/255 for j in (1,3,5)]))
        if n in mount or n=='deck':
            viewer[n] = dict(**v.mesh(guide if n==RAIL else a),color=c,step=step)
    viewer['latch'] = dict(**v.mesh(spring),color='#d8543e',step=1,
                           root=ROOT,press=PRESS,stroke=STROKE,pull=PULL,lift=RELEASE,park=14)
    path = v.P/'CAD/STEP/Quadruped-V1-AA-slide.step'
    asm.export(str(path))
    assert len(cq.importers.importStep(str(path)).solids().vals())==len(installed)
    summary = dict(print_mm=exported,holder_mm=[L,W,H],inside_mm=[2*INNER_X,2*INNER_Z,round(CEILING-FLOOR,2)],
                   neutral_ground_mm=round(min(bb[n][1][0] for n in mount)-min(b[1][0] for b in bb.values()),2),
                   sampled_poses=143,lateral_gap_mm=round(near-outside,2),driver_diam_mm=4.6,
                   step_solids=len(installed),mount_increment_mm=.5,drawer_pull_mm=PULL,
                   per_side_mm=round(TRACK-EDGE,2),lift_mm=RELEASE,press_mm=STROKE,
                   tooth_overlap_mm=round(LUG_Y-TIP_Y,2),estimated_release_gap_mm=round(free,2))
    print(summary)
    (OUT/'fit.json').write_text(json.dumps(summary,indent=2)+'\n')
    (v.P.parent/'.temp').mkdir(exist_ok=True)
    (v.P.parent/'.temp'/'aa-slide-mesh.json').write_text(json.dumps(viewer,separators=(',',':')))


if __name__=='__main__':
    main()
