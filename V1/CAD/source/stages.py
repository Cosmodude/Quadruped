"""Shared stage transforms for clearance checks and timeline generation."""
from robot import *
from aa_slide import RAIL, SLED, PULL, RELEASE, rail
def press(t):
 return min(1,max(0,(t-12.5)/.1),max(0,(13-t)/.1))

def shift(n,it,t):
 def ramp(a,b):return min(1,max(0,(t-a)/(b-a)))
 if 'leg' not in it:
  s=it['stage']
  if s==0:return [0]*3
  if t<s-1:return None
  if s==13:
   # Load the holder outside the robot. Pause to press the catch 14 mm from home.
   x=-PULL+(PULL-14)*ramp(12.25,12.5)+14*ramp(12.6,12.85)
   y=RELEASE*(1-ramp(12.85,12.9))
   if n!=SLED:y+=34*(1-ramp(12,12.25))
   return [x,y,0]
  return [u*(1-ramp(s-.95,s-.08)) for u in it['d']]
 i,j=legs[it['leg']];g=it['g'];k=it['key']
 y=-34*(1-ramp(5.04,5.88));x=z=0.
 if g==1:z+=42*(1-ramp(3.02,3.56))
 if g==2:z+=84*(1-ramp(4.02,4.56))
 if any(s in k for s in ['case','wire','cap','shaft']):
  delta=27*(1-ramp(0,.55));a=math.radians(22*g);x+=delta*math.sin(a);y-=delta*math.cos(a)
 if 'ear'in k:
  if t<.56:return None
  z+=18*(1-ramp(.56,.98))
 if 'horn'in k:z-=23*(1-ramp(1.16,1.91))
 if 'tie'in k and t<(2.24 if k.endswith('L') else 2.64):return None
 if 'lock'in k:
  if t<g+2.6:return None
  z+=20*(1-ramp(g+2.6,g+2.97))
 return [i*x,y,j*z]
if __name__=='__main__':
 init()
 guide=rail()
 def bounds(a):
  b=a.BoundingBox()
  return [(b.xmin,b.xmax),(b.ymin,b.ymax),(b.zmin,b.zmax)]
 bb={n:bounds(a) for n,a in solids.items()}
 seen=set();flags=[];tested=0
 # Prune pairs whose translated envelopes cannot meet in any frame.
 frames=[{n:shift(n,it,r/20) for n,it in instances.items()} for r in range(261)]
 ext={}
 for n,q in bb.items():
  moves=[f[n] for f in frames if f[n] is not None]
  ext[n]=[(x+min(u[k] for u in moves),y+max(u[k] for u in moves)) for k,(x,y) in enumerate(q)]
 def overlap(a,b,d=(0,0,0)):return all(min(y,v+j)-max(x,u+j)>1e-5 for (x,y),(u,v),j in zip(a,b,d))
 def test(a,b,names,when):
  vol=sum(x.Volume() for x in a.intersect(b).Solids())
  if vol>1e-4:flags.append((names,when,vol));print(flags[-1],flush=True)
 for n,m in combinations(solids,2):
  if not overlap(ext[n],ext[m]):continue
  # Internal approach paths on the four identical corner assemblies are reflections.
  u,v=instances[n].get('leg'),instances[m].get('leg')
  if u==v and u in ['RR','RL','FL']:continue
  for r,f in enumerate(frames):
   a,b=f[n],f[m]
   if a is None or b is None:continue
   d=tuple(round(y-x,6) for x,y in zip(a,b))
   if d==(0,0,0) or (n,m,d) in seen:continue
   seen.add((n,m,d))
   if not overlap(bb[n],bb[m],d):continue
   # The flexure/raised lug clearance is checked separately by aa_slide.py.
   def rigid(key):
    return guide if key==RAIL and press(r/20)>0 else solids[key]
   tested+=1;test(rigid(n),rigid(m).translate(d),(n,m),r/20)
 # Driver used at insertion, offset from the screw head by 0.02 mm.
 for n,a in solids.items():
  it=instances[n];key=it['key']
  if 'ear' in key or 'lock' in key:
   if it['leg']!='FR':continue
   t=.99 if 'ear' in key else 3.99 if key=='Hlock' else 4.99
   b=bb[n];tool=cyl(sum(b[0])/2,sum(b[1])/2,b[2][1]+.02,2.3,26)
  elif 'Bolt' in n or 'Deck' in n:
   t=it['stage'];b=bb[n]
   tool=post(sum(b[0])/2,sum(b[2])/2,b[1][1]+.02 if 'Deck' in n else b[1][0]-32.02,2.3,32)
  else:continue
  tool=tool.translate(tuple(shift(n,it,t)));tb=bounds(tool)
  for m,b in solids.items():
   d=shift(m,instances[m],t)
   if d is not None and overlap(tb,bb[m],d):test(tool,b.translate(tuple(d)),('driver '+n,m),t)
 r=dict(samples=len(frames),pairs_tested=tested,flags=flags)
 print(r);(P/'Assembly/review/assembly.json').write_text(json.dumps(r,indent=2))
 assert not flags
