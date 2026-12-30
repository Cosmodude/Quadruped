from stages import *
items=json.loads((P/'Assembly/review/meshes.json').read_text())['items']
frames={};ids={}
for n,it in items.items():
 values=[[round(u,5) for u in v] if v is not None else None for v in (shift(n,it,r/20) for r in range(261))]
 k=json.dumps(values,separators=(',',':'))
 if k not in frames:frames[k]=len(frames)
 ids[n]=frames[k]
(P/'Assembly/review/timeline.json').write_text(json.dumps(dict(ids=ids,press=[press(r/20) for r in range(261)],paths=[json.loads(k) for k in frames]),separators=(',',':')))
