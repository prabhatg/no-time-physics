"""Independent cross-log assertions, including all sign tests."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from math import factorial
def rows(f,key):
    return [s.split()[1:] for s in Path(f+'.log').read_text().splitlines() if s.startswith(key+' ')]
cyc=rows('fermion','exact')
assert len(cyc)==456
odd=0
for r,m,p,q,z,u,t,h,s in cyc:
    p,q=int(p),int(q)
    if (p+q)%2:
        assert F(u)==0 and F(h)==0 and F(t)>0 and F(s)<0
        odd+=1
    elif p==q:
        assert (-1)**(p-1)*F(t)>0 and min(F(s),F(h))>0
print('odd',odd,'balanced',len(rows('fermion','balanced')))
data=rows('orders','order')
assert Counter(int(r[0]) for r in data)=={n:factorial(n) for n in range(7)}
vals={r[1]:F(r[-1]) for r in data}
assert vals['21']==F(next(row[4] for row in cyc if row[:4]==['0','2','2','2']))
assert vals['321']==F(next(row[2] for row in rows('fermion','theta') if row[:2]==['0','2']))
print('orders states interior-bridges neg trivial pos',len(data),sum(int(r[3]) for r in data),
      sum(int(r[5]) for r in data),sum(F(r[-1])<0 for r in data),sum(int(r[6])==0 for r in data),
      sum(int(r[6])>0 and F(r[-1])>0 for r in data))
assert len(rows('source','source'))==32
assert len(rows('crossed','batch'))==256
for r in rows('fermion','balanced'):
    if r[0:2]==['1','2'] and int(r[2]) in [2,3,8,96]:print('rank',*r)
