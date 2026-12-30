from build import *
def bounds(a):
 b=a.BoundingBox()
 return [(b.xmin,b.xmax),(b.ymin,b.ymax),(b.zmin,b.zmax)]
def hit(a,b):
 if any(max(x,u)>=min(y,v)-1e-5 for (x,y),(u,v) in zip(bounds(a),bounds(b))): return 0.
 return sum(s.Volume() for s in a.intersect(b).Solids())
poses={}; bad=[]
def check(name,a,n,b,state):
 v=hit(a,b)
 if v>1e-5: bad.append((name,n,state,round(v,4)))
angles=list(range(12,33,2)); knees=list(range(-56,-31,2))
for name,(g,a,_) in parts.items():
 for n,(j,b,_) in parts.items():
  if g>j or (g==j and name>=n):continue
  # Test adjacent links in their respective base frames.
  for h in angles if g==0 and j>0 else [0]:
   for k in knees if g<2 and j==2 else [0]:
    key=n,h,k
    if key not in poses: poses[key]=pose(b,j,h,k)
    check(name,a,n,poses[key],(h,k))
# Fork insertion from below at 1 mm intervals in the local coordinate system.
for i,prefix in enumerate('HK'):
 for d in range(25,-1,-1):
  for n,(j,b,_) in parts.items():
   if n.startswith(prefix) and j==i and 'ear' not in n:
    check('fork',frames[i],n,move(b,dy=-d),d)
# Inspect screw access with a 4.6 mm driver shank.
for prefix,i in zip('HK',[0,1]):
 for x in [-PITCH/2,PITCH/2]:
  tool=cyl(OFFSET+x,0,3.4,2.3,32)
  if i: tool=move(tool,0,-L,KZ)
  for n,(j,b,_) in parts.items():
   if i==j:check('driver',tool,n,b,'ear')
 for n,(j,b,_) in parts.items():
  if i+1==j:check('driver',cyl(0,0,16.39,2.3,32),n,b,'lock')
print('Intersection flags',len(bad),bad[:12])
report={'poses':len(angles)*len(knees),'hip_deg':angles,'knee_relative_deg':knees,'interferences_mm3':bad}
def torques(h,k):
 a,b=map(math.radians,(h,h+k))
 x=L*math.sin(a)+R*math.sin(b)
 y=L*math.cos(a)+R*math.cos(b)
 return [round(v,4) for v in (x,y,.015*abs(x),.015*abs(R*math.sin(b)))]
report['toe_x_drop_mm_hip_knee_kgf_cm_150g']=torques(22,-44)
report['max_grid_hip_knee_kgf_cm_150g']=[max(torques(h,k)[i] for h in angles for k in knees) for i in (2,3)]
report['step_solids']=len(cq.importers.importStep(str(P/'models/Q01-A.step')).solids().vals())
print(report if not bad else 'FIX')
(P/'review/checks.json').write_text(json.dumps(report,indent=2))
assert not bad and report['step_solids']==len(parts)
