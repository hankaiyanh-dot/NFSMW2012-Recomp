#!/usr/bin/env python3
"""Summarize per-frame Metal wait diagnostics without changing runtime."""
from pathlib import Path
import sys,re,json,statistics,collections
p=Path(sys.argv[1]);start=int(sys.argv[2]) if len(sys.argv)>2 else 0;end=int(sys.argv[3]) if len(sys.argv)>3 else 2**63
frames={}
rx=re.compile(r'Metal: frame (\d+): ([\d.]+) ms, ([\d.]+) ms waiting for the GPU(.*?); (\d+) command buffer\(s\)(.*)')
for l in p.open(errors='replace'):
 m=rx.search(l)
 if not m:continue
 i=int(m[1])
 if start<=i<=end:
  frames[i]=(float(m[2]),float(m[3]),int(m[5]),dict((k,(float(t),int(n))) for k,t,n in re.findall(r'(\w+)=([\d.]+)ms/(\d+)',m[4])),dict((k,int(v)) for k,v in re.findall(r'(\w+)=(\d+)',m[6])))
def stats(a):
 a=sorted(a)
 return dict(mean=round(statistics.mean(a),3),median=round(statistics.median(a),3),p95=a[int(.95*(len(a)-1))],max=max(a)) if a else {}
if not frames:raise SystemExit('no samples')
rows=list(frames.values());n=len(rows);r=collections.defaultdict(lambda:[0.,0,0]);kinds=collections.Counter()
for f in rows:
 for k,(t,c) in f[3].items():r[k][0]+=t;r[k][1]+=c;r[k][2]+=1
 kinds.update(f[4])
report=dict(source=str(p),start=min(frames),end=max(frames),n=n,frame_ms=stats([f[0] for f in rows]),wait_ms=stats([f[1] for f in rows]),command_buffers=stats([f[2] for f in rows]),wait_reasons={k:dict(total_ms=round(v[0],2),mean_ms_per_frame=round(v[0]/n,3),calls=v[1],frames=v[2]) for k,v in sorted(r.items(),key=lambda x:-x[1][0])},buffer_kinds=dict(kinds.most_common()))
print(json.dumps(report,indent=2))
