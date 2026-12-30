"""V1 / dry walker. +X nose, +Y up, +Z right. All coordinates in millimetres."""
from leg import *
from functools import lru_cache
from collections import defaultdict
AX=36.; Z=33.; D=12.; TOP=15.; PIL=1.5
# Horizontal parts drawn in X / lateral, extruded vertically. Use left-handed X,Z in plan.
def flat(a):return a.rotate((0,0,0),(1,0,0),-90)
def pad(x,z,y,l,w,h,r=0):return flat(box(x,-z,y,l,w,h,r))
def post(x,z,y,r,h):return flat(cyl(x,-z,y,r,h))
def top_screw(x,z,y,up=False):
 a=screw(0,0,8,PIL/2)
 a=a.rotate((0,0,0),(1,0,0),90 if up else -90)
 return a.translate((x,y,z))
signs=[-1,1]
corners=[(i,j) for i in signs for j in signs]
legs={'FR':(1,1),'FL':(1,-1),'RR':(-1,1),'RL':(-1,-1)}
def orient(a,i,j):
 if i<0:a=a.mirror('YZ')
 if j<0:a=a.mirror('XY')
 return a
def corner(a,i,j):return orient(a,i,j).translate((i*AX,0,j*Z))
# Replace the bench plate with a compact fork. Flat front face against the bed.
def fork():
 a=frame().cut(box(0,17,-2,62,10,10)).translate((0,0,-T))
 for s in signs:
  x=OFFSET+14.9*s
  a=a.fuse(box(x,8,-9.2,6.6,8,8,1))
  a=a.cut(post(x,-4.7,6, PIL/2,7))
 return a.clean()
def chassis():
 a=pad(0,0,D,124,66,3,6)
 for i,j in corners:
  for k in signs:a=a.cut(post(i*(AX+OFFSET+14.9*k),j*(Z-4.7),11,1.22,6))
  a=a.cut(post(i*15,j*28,11,1.22,6))
  x,z=i*20,j*12.5
  a=a.fuse(pad(x,z,-4,7,6.6,16,1.9)).cut(post(x,z,-5,PIL/2,7))
  a=a.cut(pad(i*5.6,j*22,11,8.2,13,6,2.2))
  a=a.cut(pad(i*38,j*24.5,11,10,7,6,2.8))
 for i in signs:
  for x in [0,13,28,42]:a=a.cut(pad(i*x,0,11,6,10,6,2)) if i==1 or x else a
  a=a.cut(pad(52*i,0,11,8,21,6,2.7))
 return a.clean()
def cradle():
 a=pad(0,0,-6.6,69,22,2.6,3)
 for i,j in corners:
  a=a.fuse(pad(i*20,j*12,-6.6,10,8,2.6,2.3))
  a=a.cut(post(i*20,j*12.5,-7,1.22,5))
 for i in signs:
  a=a.fuse(pad(i*33.35,0,-5,2.3,17,5,.85))
  a=a.fuse(pad(0,i*9.95,-5,28,2.1,5,.9))
 return a.clean()
def guard():
 a=pad(0,0,36,118,63,2.4,8)
 # Long rails support the curved shell at the screw stations. Roof prints exterior down.
 for i,j in corners:
  x,z=i*15,j*28
  a=a.fuse(pad(x,z,15,8,7,21,2.35)).cut(post(x,z,14,PIL/2,7))
 for j in signs:
  a=a.fuse(pad(0,j*30.25,31,100,2.5,5,1.1))
 for i in signs:
  for k in range(5):
   x=i*(10+8*k)
   a=a.cut(pad(x,0,35,4.2,35-k*3,5,2))
 # Directional chevron and two open nose windows
 a=a.cut(flat(plate([(46,-10),(50,-10),(56,0),(50,10),(46,10),(52,0)],35,5,.8)))
 for j in signs:a=a.cut(pad(-50,11*j,35,4.2,12,5,2))
 return a.clean()
def gauge():return pocket(box(0,0,0,16.4,39,T,3.3)).fuse(frame().translate((0,-30,0))).clean()
def printer(a,turn=0):
 b=a.rotate((0,0,0),(1,0,0),turn) if turn else a
 q=b.BoundingBox()
 return b.translate((-(q.xmax+q.xmin)/2,-(q.ymax+q.ymin)/2,-q.zmin))
def save_stl(a,n):
 path=P/'STL'/(n+'.stl')
 a.exportStl(str(path),tolerance=.015,angularTolerance=.10)
 m=trimesh.load_mesh(path)
 assert m.is_volume and m.body_count==1,(n,m.is_volume,m.body_count)
 return dict(mm=m.extents.round(2).tolist(),cc=round(m.volume/1000,3))
# Items have unique instances and share tessellations when repeated.
library={}; instances={}; solids={}; printables={}
def record(key,a,c):
 if key not in library:
  assert a.isValid() and len(a.Solids())==1,key
  library[key]=(a,c)
def body(name,a,c,stage,delta=(0,32,0)):
 record(name,a,c)
 instances[name]=dict(key=name,stage=stage,d=delta)
 solids[name]=a
def init():
 dk,bt,cv=chassis(),cradle(),guard()
 printables.update({'10-deck':printer(dk,-90),'11-battery-tray':printer(bt,90),'12-guard':printer(cv,-90)})
 body('deck',dk,'#253d52',0,(0,0,0))
 body('tray',bt,'#344f61',8,(0,-49,0))
 body('guard',cv,'#f2e8d4',12,(0,56,0))
 for i,j in corners:
  body('trayBolt%d%d'%(i+1,j+1),top_screw(i*20,j*12.5,-6.6,True),COL['metal'],9,(0,-65,0))
  body('guardBolt%d%d'%(i+1,j+1),top_screw(i*15,j*28,12,True),COL['metal'],13,(0,-50,0))
 # Pack supported on a soft pad between the rails. Clear gaps are intentional.
 body('pad',pad(0,0,-4,60,16,1,0.8),'#556577',7,(0,-38,0))
 body('battery',pad(0,0,-3,63,16,14,1.85),'#d9a12a',7,(0,-38,0))
 body('topPad',pad(0,0,11,60,16,1,.8),'#556577',7,(0,-38,0))
 # Reserved footprints, not production electronics or exact connector geometry.
 for n,x,z,w,d in [('cpu',-29,0,42,10),('bec',31,-8,36,10),('bus',30,13,27,10)]:
  body(n+'Tape',pad(x,z,15,w,d,1,.7),'#b0c8ca',10)
 body('espBoard',pad(-29,0,16,56,29,1.6,1.6),'#165758',10)
 body('shield',pad(-15,0,17.6,17,17,3.2,1),'#bcc6cb',10)
 body('usb',pad(-55,0,17.6,7,8,3.3,.4),'#aab2c2',10)
 body('processor',pad(-39,0,17.6,8,8,1.6,.5),'#1d2c39',10)
 for j in signs:body('pinRail'+str(j+1),pad(-29,j*12.7,17.6,48,2.5,4,.45),'#182731',10)
 body('regulator',pad(31,-8,16,43,21,10,1.9),'#784880',10)
 body('busBoard',pad(30,13,16,32,11,1.6,.6),'#186a65',10)
 body('headers',pad(30,13,17.6,20.32,7.62,2.5,.45),'#293644',10)
 for k in range(8):body('servoPlug'+str(k),pad(30+(k-3.5)*2.54,13,20.1,2.46,7.6,12,.25),'#324253',11)
 # Plug pair occupies a side opening so pack can disconnect without removing the shell.
 body('xt30',pad(-49,0,1.5,17,10,6,1.3),'#f5b630',11,(0,-30,0))
 parts['hip']=(0,fork(),'#314d62')
 printables['00-gauge']=printer(gauge(),180)
 for name,(g,a,c) in parts.items():
  if name in ('hip','thigh','shin'):
   n={'hip':'01-fork','thigh':'02-thigh','shin':'03-shin'}[name]
   printables[n]=printer(a,180)
   if name!='shin':printables[n+'-mirror']=printer(a.mirror('YZ'),180)
  record(name,a,c)
 for side,(i,j) in legs.items():
  for name,(g,a,c) in parts.items():
   n=side+'_'+name
   instances[n]=dict(key=name,leg=side,g=g)
   solids[n]=corner(pose(a,g,22,-44),i,j)
  for k in signs:
   x=i*(AX+OFFSET+14.9*k)
   body(side+'Deck'+str(k+1),top_screw(x,j*(Z-4.7),TOP),COL['metal'],6,(0,36,0))
def write():
 specs={}
 for name,a in printables.items():
  specs[name]=save_stl(a,name);print(name,specs[name],flush=True)
  if name!='00-gauge':cq.exporters.export(a,str(P/f'CAD/STEP/{name}.step'))
 (P/'Assembly/review/parts.json').write_text(json.dumps(specs,indent=2))
 data={k:dict(**mesh(a),color=c) for k,(a,c) in library.items()}
 (P/'Assembly/review/meshes.json').write_text(json.dumps(dict(geo=data,items=instances,legs=legs,A=AX,Z=Z,K=KZ,L=L,R=R),separators=(',',':')))
 for sub in [False,True]:
  asm=cq.Assembly(name='FR' if sub else 'Quadruped_V1')
  for n,a in solids.items():
   if sub and not n.startswith('FR'):continue
   c=library[instances[n]['key']][1]
   asm.add(a,name=n,color=cq.Color(*[int(c[j:j+2],16)/255 for j in [1,3,5]]))
  asm.export(str(P/'CAD/STEP'/('FR-leg.step' if sub else 'Quadruped-V1.step')))
 print('solids',len(solids))
if __name__=='__main__':init();write()
