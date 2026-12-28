"""Q01 A. Millimetres. Local Z points out of each servo, local -Y points down."""
import cadquery as cq, math, json, trimesh
from pathlib import Path
from itertools import combinations
P=Path(__file__).resolve().parents[1]
for f in ['prints','review','models']: (P/f).mkdir(exist_ok=True)
L=42.; R=46.  # knee axis, toe centre
T=5.; SLOT=23.6; PITCH=27.6; PILOT=1.45; OFFSET=5.5
FRONT=15.0; POCKET=1.65; BACK=FRONT-POCKET; KZ=BACK+T
HORN_L=32.; HORN_T=1.6; TIE_Y=10.
COL={'hip':'#29415a','thigh':'#ff8038','shin':'#18a49d','servo':'#2063bd','cap':'#3387dc','metal':'#b7c6d5','horn':'#faf4df','ties':'#242f42','lead':'#814723','plus':'#df4930','sig':'#ffae38'}
def box(x,y,z,w,d,h,r=0):
 a=cq.Workplane('XY').box(w,d,h,centered=(True,True,False))
 if r: a=a.edges('|Z').fillet(r)
 return a.val().translate((x,y,z))
def cyl(x,y,z,r,h):
 return cq.Solid.makeCylinder(r,h,(x,y,z))
def plate(poly,z,h,rad):
 a=cq.Workplane('XY').polyline(poly).close().extrude(h)
 if rad: a=a.edges('|Z').fillet(rad)
 return a.val().translate((0,0,z))
def frame(hip=False):
 # Fork allows the cable and base of the servo to slide in from the open end.
 w=25 if hip else 18.5
 a=box(OFFSET,2.5,0,2*w,20,T,2.8)
 a=a.cut(box(OFFSET,-4, -1,SLOT,21, T+2,.42))
 for s in [-1,1]:
  a=a.cut(cyl(OFFSET+s*PITCH/2,0,-1,PILOT/2,T+2))
  if hip:
   for y in [-2,7]: a=a.cut(cyl(OFFSET+21*s,y,-1,1.7,T+2))
 return a
def pocket(a):
 # Double-arm horn against a flat shoulder. Narrow retention slots outside its edge.
 end=HORN_L/2+.6
 cut=plate([(-2.45,-end),(2.45,-end),(3.35,0),(2.45,end),(-2.45,end),(-3.35,0)],-1,1+POCKET,.65)
 a=a.cut(cut).cut(cyl(0,0,-1,4.15,1+POCKET)).cut(cyl(0,0,-1,2.95,T+2))
 for s in [-1,1]:
  for u in [-1,1]: a=a.cut(box(s*4.25,u*TIE_Y,-1,2.05,3.35,T+2,.42))
 return a.clean()
def link(knee=False):
 if knee:
  a=plate([(-8.2,19.5),(8.2,19.5),(8.2,-18),(5.3,-R),(-5.3,-R),(-8.2,-18)],0,T,3.3)
  a=a.fuse(cyl(0,-R,0,5.4,T)).clean()
  a=a.cut(box(0,-30.5,-1,5.3,18,T+2,2.6))
 else:
  a=box(0,-7.25,0,16.4,53.5,T,3.3).fuse(frame().translate((0,-L,0))).clean()
  a=a.cut(box(0,-23,-1,7,8,T+2,3.3))
 return pocket(a)
def horn():
 a=plate([(-1.8,16),(1.8,16),(2.95,0),(1.8,-16),(-1.8,-16),(-2.95,0)],FRONT-HORN_T,HORN_T,1.45)
 a=a.fuse(cyl(0,0,10.7,3.65,4.3)).clean().cut(cyl(0,0,10.6,2.46,2.5)).cut(cyl(0,0,11,1.06,6))
 for s in [-1,1]:
  for y in [5.8,7.9,10,12.1,14.2]: a=a.cut(cyl(0,y*s,13,.52,3))
 return a
def strap(y):
 # Closed shape only. Elastic threading and pawl teeth omitted.
 outer=box(0,0,-1.25,9.4,6.85,2.5,1.22)
 inner=box(0,0,-2,7.6,5.05,4,.32)
 a=outer.cut(inner).rotate((0,0,0),(1,0,0),90).translate((0,y,(BACK+T+FRONT-HORN_T)/2))
 return a.fuse(box(4.1,y,KZ+.08,4.3,4.3,3.25,.45)).clean()
def hardware():
 body=box(OFFSET,0,-16,22.7,12.2,22.4,.65)
 tabs=box(OFFSET,0,0,32.2,12,2,.65)
 for s in [-1,1]: tabs=tabs.cut(cyl(OFFSET+s*PITCH/2,0,-1,1.16,4))
 body=body.fuse(tabs).clean()
 cap=cyl(0,0,6.4,5.81,4).fuse(cyl(6,0,6.4,2.8,4)).clean()
 return body,cap,cyl(0,0,10.4,2.4,2.65).cut(cyl(0,0,10.3,.9,3))
def screw(x,z,length,r):
 a=cyl(x,0,z-length,r,length).fuse(cyl(x,0,z,2,1.38))
 return a.cut(box(x,0,z+.7,2.95,.58,1)).cut(box(x,0,z+.7,.58,2.95,1))
def move(a,dx=0,dy=0,dz=0,ang=0):
 return a.rotate((0,0,0),(0,0,1),ang).translate((dx,dy,dz))
def pose(a,g,h,k):
 if g==0:return a
 if g==2:a=move(a,0,-L,KZ,k)
 return move(a,ang=h)
frames=[move(frame(True),dz=-T),move(link(),dz=BACK),move(link(True),dz=BACK)]
parts={}
def add(name,g,a,c):
 assert a.isValid() and len(a.Solids())==1,name
 parts[name]=(g,a,COL[c])
for g,name in enumerate(['hip','thigh','shin']): add(name,g,frames[g],name)
for i,p in enumerate(['H','K']):
 v=(0,-L,KZ) if i else (0,0,0)
 for n,a,c in zip(['case','cap','shaft'],hardware(),['servo','cap','horn']):
  add(p+n,i,move(a,*v),c)
 for s,side in [(-1,'L'),(1,'R')]:
  add(p+'ear'+side,i,move(screw(OFFSET+s*PITCH/2,2,6.5,PILOT/2),*v),'metal')
  add(p+'tie'+side,i+1,strap(s*TIE_Y),'ties')
 add(p+'horn',i+1,horn(),'horn')
 add(p+'lock',i+1,screw(0,FRONT,4,.85),'metal')
 # Visible lengths of three conductors. Free tails and plug to external tester omitted.
 for j,c in enumerate(['lead','plus','sig']):
  lead=cq.Solid.makeCylinder(.58,23,(-5.85,(j-1)*1.25,-13.8),(-1,0,0))
  add(p+'wire'+str(j),i,move(lead,*v),c)
def mesh(a):
 pts,faces=a.tessellate(.04,.16)
 return dict(v=[round(n,5) for pt in pts for n in pt.toTuple()],f=[n for t in faces for n in t])
if __name__=='__main__':
 data={}; asm=cq.Assembly(name='Q01_A')
 for name,(g,a,c) in parts.items():
  data[name]=dict(g=g,color=c,**mesh(a))
  asm.add(pose(a,g,22,-44),name=name,color=cq.Color(*[int(c[j:j+2],16)/255 for j in [1,3,5]]))
 asm.export(str(P/'models/Q01-A.step'))
 (P/'review/meshes.json').write_text(json.dumps(dict(items=data,L=L,R=R,KZ=KZ),separators=(',',':')))
 gauge=pocket(box(0,0,0,16.4,39,T,3.3)).fuse(frame().translate((0,-30,0))).clean()
 for i,(name,a) in enumerate(zip(['00-fit-gauge','01-hip','02-thigh','03-shin'],[gauge,*frames])):
  if i: cq.exporters.export(a,str(P/f'models/{name}.step'))
  if i!=1: a=a.rotate((0,0,0),(1,0,0),180)
  b=a.BoundingBox(); a=a.translate((-(b.xmin+b.xmax)/2,-(b.ymin+b.ymax)/2,-b.zmin))
  out=P/f'prints/{name}.stl'
  a.exportStl(str(out),tolerance=.02,angularTolerance=.12)
  m=trimesh.load_mesh(out)
  print(name,m.extents,m.volume*.00124,m.is_volume,m.body_count,flush=True)
  assert m.is_volume and m.body_count==1
