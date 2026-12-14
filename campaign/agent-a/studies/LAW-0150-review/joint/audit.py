from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
from math import prod
def cost(i):
 if i in (0,6,8,11,12,14,16,18,20,24):return 1
 if i in (2,4,7,10,9,17,23):return 2
 return 3
def tangent(j):return cost(j)==1 or j in (9,10,21)
def clean(r):return {i:v for i,v in r.items() if v}
for n in range(3,8):
 path={3:'cubic0111.csv',4:'full.dat'}.get(n,f'R{n}.dat')
 expected=defaultdict(int)
 for line in open(path):
  i,*m,c=line.split()
  i=int(i);m=list(map(int,m))
  if n==7 and not tangent(i):continue
  extra={9:(11,-1),10:(8,-1),21:(24,3)} if n<=4 else {}
  for p in product(*[[(j,1)]+([extra[j]] if j in extra else []) for j in m]):
   t=tuple(sorted(j for j,a in p))
   if sum(map(cost,t))<=7:
    expected[i,t]+=prod(a for j,a in p)*Q(c)*(-12**3 if n==3 else 1)
 actual={}
 count=0
 for line in open(f'A{n}.dat'):
  i,*m,c=map(int,line.split())
  if m[-1]>=26:count+=1;continue
  if sum(map(cost,m))<=7:actual[i,tuple(m)]=c
 print(n,len(actual),len(clean(expected)),count,'mixed')
 assert actual==clean(expected),list(set(actual.items())^set(clean(expected).items()))[:3]
print('VERIFIED all fixed input entries and implicit zeros on shared supports')
