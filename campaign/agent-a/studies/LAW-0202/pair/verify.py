"""Independent flow multiplicities by dynamic programming on packed lattice edges."""
from collections import defaultdict
from flint import arb as A,ctx
import csv
ctx.prec=120
# encode directions as powers of 17; a six-step prefix cannot wrap
# net traversal uses the signed generator of each positively oriented edge
delta=[17**i for i in range(4)]
sites={(0,()):1}
for k in range(1,7):
 nxt=defaultdict(int)
 for (point,flow),multiplicity in sites.items():
  for axis,d in enumerate(delta):
   for sign in (1,-1):
    target=point+sign*d
    edge=min(point,target)*4+axis
    counters=dict(flow)
    counters[edge]=counters.get(edge,0)+sign
    if counters[edge]==0: del counters[edge]
    nxt[target,tuple(sorted(counters.items()))]+=multiplicity
 sites=nxt
 if k%2==0:
  best=defaultdict(int)
  for (x,flux),n in sites.items():best[x]=max(n,best[x])
  row=open('classes.log').readlines()[k//2-1].split()
  assert list(map(int,row[:3]))==[k,sum(best.values()),sum(sites.values())]
  print(k,len(best),len(sites),sum(best.values()))
# Free dimensionless susceptibility at E=P=0. Inscribed ball of radius one.
a=A(1)/2**20
free=((1+1/a**2).log()-1+1/(1+1/a**2))/(16*A.pi()**2)
costs={r[0]:[A(i)/10**18 for i in r[1:]] for r in map(str.split,open('../static/work.log')) if r[0] in ('deep','shallow')}
b=A(open('bounds.log').readlines()[-1].split()[-2])/10**8
assert b<A('.097')<A('.146')<costs['deep'][0]<costs['shallow'][1]<A('.154')<free
print('free lower in 1e-9',int((free*10**9).floor().unique_fmpz()))
print('costs ordered, free unstable, contact no pole')
