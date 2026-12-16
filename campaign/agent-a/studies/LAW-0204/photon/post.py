from pathlib import Path
from fractions import Fraction as F
import csv
lines=[line for line in Path('data.log').read_text().splitlines() if not line.startswith('#')]
assert len(lines)==30
cases=[]
for row in csv.reader(lines):
    tag=row[0]
    L=int(row[1])
    k=int(row[2]) if tag=='probe' else 0
    cases.append((L,tag,k))
    if tag=='soft':
        z0,c1,c2,c2log=map(int,row[2:])
        assert z0>0 and c1< -1 and min(c2,c2log)>0
    elif tag=='probe':
        heat,mass,lo,eh,sm,rh,rm=map(int,row[3:])
        assert mass>lo+1>heat+2>0
        assert min(sm,rh,rm)>0 and max(rh,rm)+1<10**10
        assert F(eh,10**12)>F(13,1+4*k*k*L*L)
    else:
        u,v,w,d=map(int,row[2:])
        assert min(u,v,w)>0
        assert (d>0 if tag=='heat' else d< -1)
assert cases==[(l,tag,k) for l in (4,8,16,64,128)
               for tag,k in [('soft',0),('probe',4),('probe',2),('probe',1),('heat',0),('mass',0)]]
print('15 low-frequency inequalities, 10 curvature signs, 5 determinant failures')
