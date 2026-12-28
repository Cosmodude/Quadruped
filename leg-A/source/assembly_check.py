"""Sample the rigid translations in view.js. Retainers appear closed as in the viewer."""
from build import *
def shift(n,g,t):
 def ramp(a,b):return max(0,min(1,(t-a)/(b-a)))
 x=[-67*(1-ramp(4,4.5)),0,67*(1-ramp(6,6.5))][g];y=0
 z=[0,40*(1-ramp(4.5,5)),78*(1-ramp(6.5,7))][g]
 if any(tk in n for tk in ('case','cap','shaft','wire')):
  theta=math.radians(22*g)
  dy=-27*(1-ramp(0,.92));x-=dy*math.sin(theta);y+=dy*math.cos(theta)
 if 'ear' in n:z+=26*(1-ramp(1,1.88))
 if 'horn'in n:z-=25*(1-ramp(2.24,2.95))
 if 'lock'in n:
  start=5 if g==1 else 7
  if t<start:return None
  z+=26*(1-ramp(start,start+.88))
 if 'tie'in n and t<(3.25 if n.endswith('L') else 3.7):return None
 return x,y,z
s={n:pose(a,g,22,-44) for n,(g,a,_) in parts.items()}
b={n:a.BoundingBox() for n,a in s.items()}
boxes={n:[(a.xmin,a.xmax),(a.ymin,a.ymax),(a.zmin,a.zmax)] for n,a in b.items()}
seen=set();flags=[];booleans=0
for i in range(161):
 shifts={n:shift(n,g,i/20) for n,(g,_,_) in parts.items()}
 for n,m in combinations(s,2):
  if shifts[n]==None or shifts[m]==None:continue
  d=tuple(round(v-u,6) for u,v in zip(shifts[n],shifts[m]))
  key=(n,m,d)
  if key in seen:continue
  seen.add(key)
  if any(max(x,u+j)>=min(y,v+j)-1e-5 for (x,y),(u,v),j in zip(boxes[n],boxes[m],d)):continue
  booleans+=1
  a=s[n].intersect(s[m].translate(d))
  volume=sum(v.Volume() for v in a.Solids())
  if volume>1e-4:flags.append([n,m,i/20,round(volume,4)])
r=dict(samples=161,unique_pair_poses=len(seen),boolean_tests=booleans,interferences=flags)
print(str(r)[:500]);(P/'review/assembly-checks.json').write_text(json.dumps(r,indent=2))
assert not flags
