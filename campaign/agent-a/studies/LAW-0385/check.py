"""No search. Exact corner differences prove unit coverage, then verify every Rouché disk."""
from outer385 import C,R,params,certify
from collections import Counter
from fractions import Fraction
from concurrent.futures import ProcessPoolExecutor
def rect(t,s,a,b):
 return Counter({(t,s):1,(t+a,s+b):1,(t,s+b):-1,(t+a,s):-1})
def proof(row):
 i,t,s,a,b,x,y,r,ratio=row
 t,s,a,b=map(R,[t,s,a,b])
 pts=[params(i,t+j*a,s+k*b) for j in [0,1] for k in [0,1]]
 value=certify(C(x,y),R(r),pts)
 assert value and value<1 and abs(ratio-value)<1e-6
 return value
if __name__=='__main__':
 rows=[]
 with open('certificates.tsv') as f:
  for line in f:
   i,*w=line.split()
   rows.append((int(i),*map(float,w)))
 with ProcessPoolExecutor(max_workers=4) as pool:
  for side in range(4):
   total=Counter()
   part=[v for v in rows if v[0]==side]
   for i,t,s,a,b,*rest in part:
    assert a>0 and b>0
    total.update(rect(*map(Fraction,[t,s,a,b])))
   assert total==rect(0,-1,1,2)
   print(side,len(part),'%.7g'%max(pool.map(proof,part,chunksize=12)),flush=True)
 assert all(0<=v[0]<4 for v in rows)
