from pathlib import Path
params=[]
for line in (Path(__file__).resolve().parents[1]/"polar.log").read_text().splitlines():
    l=line.split()
    if len(l)>10 and l[0] in ('Wilson','staggered') and l[1]=='0.1':
        params.append([l[0],l[0]=='staggered',float(l[6]),float(l[10])])
assert len(params)==2
