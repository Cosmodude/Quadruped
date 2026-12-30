from robot import *
import time
init()
def bounds(a):
 b=a.BoundingBox()
 return [(b.xmin,b.xmax),(b.ymin,b.ymax),(b.zmin,b.zmax)]
def intersects(a,b,d=(0,0,0)):return all(min(v,y+j)-max(u,x+j)>0.0001 for (u,v),(x,y),j in zip(a,b,d))
bb={n:bounds(a) for n,a in solids.items()}
flags=[]
def check(a,b,name,context):
 vol=sum(v.Volume() for v in a.intersect(b).Solids())
 if vol>1e-4:flags.append((name,context,round(vol,4)));print(flags[-1],flush=True)
for n,m in combinations(solids,2):
 if intersects(bb[n],bb[m]):check(solids[n],solids[m],(n,m),'standing')
def dimensions(b):return [round(max(q[i][1] for q in b.values())-min(q[i][0] for q in b.values()),2) for i in (0,2,1)]
print('size',dimensions(bb),'static flags',len(flags),flush=True)
# Rigid motions in local frames, using reflection symmetry for other legs.
# The angular range never crosses the sagittal or transverse centre planes.
H=range(12,33,2); K=range(-56,-31,2)
unique=set();planes=[999]*2;full={n:list(q) for n,q in bb.items()}
for h in H:
 for k in K:
  for n,(g,a,_) in parts.items():
   if not g:continue
   key=(n,h,k if g==2 else None)
   if key in unique:continue
   unique.add(key);q=corner(pose(a,g,h,k),1,1);b=bounds(q)
   planes=[min(planes[0],b[0][0]),min(planes[1],b[2][0])]
   for r,v in bb.items():
    item=instances[r]
    if item.get('leg') and (item['leg']!='FR' or item['g']>0):continue
    if intersects(b,v):check(solids[r],q,(r,n),(h,k))
   for leg,(i,j) in legs.items():
    nn=leg+'_'+n
    for axis,s in enumerate((i,1,j)):
     x,y=b[axis];l,u=full[nn][axis]
     full[nn][axis]=(min(l,x if s==1 else -y),max(u,y if s==1 else -x))
# Knee against thigh in thigh frame, for each bend.
for k in K:
 for n,(g,a,_) in parts.items():
  if g!=2:continue
  q=pose(a,g,0,k);b=bounds(q)
  for m,(j,f,_) in parts.items():
   if j==1 and intersects(bounds(f),b):check(q,f,(n,m),k)
print('min x,z',planes,'flags',len(flags),flush=True)
summary=dict(standing_LWH_mm=dimensions(bb),motion_envelope_LWH_mm=dimensions(full),minimum_moving_part_XZ_mm=planes,samples=len(H)*len(K),overlaps=flags)
(P/'Assembly/review/checks.json').write_text(json.dumps(summary,indent=2))
assert not flags and min(planes)>0
shape=cq.importers.importStep(str(P/'CAD/STEP/Quadruped-V1-AA-slide.step'))
summary['reimport_solids']=len(shape.solids().vals());assert summary['reimport_solids']==len(solids)
(P/'Assembly/review/checks.json').write_text(json.dumps(summary,indent=2));print(summary)
