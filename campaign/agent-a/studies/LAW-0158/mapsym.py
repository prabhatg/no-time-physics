"""Stabilizer of the ambient presentation at fixed f, arbitrary smooth free P."""
from geometry import v
from bench import *
from itertools import permutations
import csv
g={next(iter(a))[0]:b for a,b in monad(v)}
def run(q,wr):
 z=next(i for i in range(2,q) if pow(i,3,q)==1)
 keep=[]
 for pi in permutations(x):
  for a,b,c in product(x,repeat=3):
   ex=(0,a,b,0,(c-a)%3,(2*c-b)%3)
   for swap in (0,1):
    idx=tuple(pi[j%3]+3*((j//3+swap)%2) for j in range(6))
    h={}
    for r in range(6):
     for m,t in g[r].items():
      k=idx[r],tuple(sorted(idx[j] for j in m))
      h[k]=t*pow(z,(sum(ex[j] for j in m)-ex[r])%3,q)%q
    shear=[{(r,mul(m,(r,))):1 for r in range(6)} for m in M(1,1)]
    v0={(r,m):t for r,l in g.items() for m,t in l.items()}
    R=frame(shear+[v0],q)
    assert len(R)==10
    rem=reduce(h,R,q)
    if not rem:keep.append((pi,ex,swap))
    wr.writerow([q,''.join(map(str,pi)),''.join(map(str,ex)),swap,len(rem),next(iter(rem.values()),0)])
 print(q,'tested',324,'including deck, lifts',len(keep))
 print('representatives fixing index 0',[(pi,e,s) for pi,e,s in keep if pi[0]==0 and e[1]==0])
with open('mapsym.csv','w',newline='') as f:
 wr=csv.writer(f,lineterminator='\n')
 wr.writerow('prime permutation powers swap nonzero residual'.split())
 for q in [10009,10039]:run(q,wr)
