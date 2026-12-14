"""One bounded simultaneous-deformation necessary-condition test."""
from ambient import *
import csv
from itertools import permutations
M=Model((0,1,1,1))
V,_=compute(M,False)
E,_=compute(M,True)
def wt(k):
 i,j,m,x=k
 return (*phase(k),(x[0]+G[i][3][0]-G[j][3][0])%3)
def plus(a,b):return tuple((x+y)%3 for x,y in zip(a,b))
def diff(a,b):return tuple((x-y)%3 for x,y in zip(a,b))
for R in (E,V):
 for d in (1,2):
  for u,q in R[d].items():assert all(wt(v)==wt(u) for v in q)
X,Y=[list(V[j]) for j in (1,2)]
A=[wt(k) for k in E[1] if char(k)==0]
T=[A[i] for i in (16,21,24)]
P=[(0,2,3),(1,2,3),(4,6,7),(5,6,7),(0,5),(1,4),(2,6),(3,7)]
Zt=[wt((-1,-1,0,mon(*m))) for m in P]
C=[r for r in csv.DictReader(open('couplings.csv')) if r['f']=='0111']
for r in C:
 assert diff(wt(Y[int(r['row'])]),wt(X[int(r['col'])]))==A[int(r['eta'])]
for name,pair in [('main',[(14,7),(21,13)]),('rival',[(0,8),(3,2)])]:
 W=[diff(wt(X[i]),wt(Y[j])) for i,j in pair]
 assert all(char(X[i])==char(Y[j])==0 for i,j in pair)
 second={plus(a,b) for a in T for b in T+Zt}|set(W)
 for h in (2,1):
  slots={(int(r['row']),int(r['col'])):int(r['eta']) for r in C if int(r['sector'])==h}
  first=[p for p,i in slots.items() if i in (16,21,24)]
  usedR,usedC=map(set,zip(*first))
  assert len(usedR)==len(usedC)==len(first)==2
  R=[i for i,y in enumerate(Y) if char(y)==h and i not in usedR]
  K=[j for j,x in enumerate(X) if char(x)==h and j not in usedC]
  allowed=[(i,j) for i in R for j in K if (i,j) in slots or diff(wt(Y[i]),wt(X[j])) in second]
  rank=max(sum(p in allowed for p in zip(R,cols)) for cols in permutations(K,len(R)))
  print(name,h,'pivots',first,'residual',R,K,'support',allowed,'total upper',rank+2)
