"""Check both cyclotomic embeddings at both split primes."""
from ast import literal_eval
from itertools import combinations as choose
from flint import nmod_poly as poly
import sympy as s
import csv
with open('hidden.log') as file:log=file.read().splitlines()
pairs=list(choose(range(4),2))
proved=set()
for p in [10009,10039]:
 assert s.isprime(p) and p%3==1
 i=next(i for i,v in enumerate(log) if v.startswith(str(p)+' empty'))
 H=literal_eval(log[i+2].split('raw ')[1])
 for conj in [False,True]:
  mapping=[0,1,3,2] if conj else list(range(4))
  signs=[-1,1,1,1] if conj else [1]*4
  for tri in choose(range(4),3):
   idx=[pairs.index(tuple(sorted((mapping[k],mapping[l])))) for k,l in choose(tri,2)]
   u=[poly([1],p),poly([0,1],p),poly([1],p)]
   u=[e*(signs[k]*signs[l]) for e,(k,l) in zip(u,choose(tri,2))]
   A=sum((H[a][b]*u[j]*u[k] for j,a in enumerate(idx) for k,b in enumerate(idx)),poly([],p))
   a,b,c=[int(A[j]) for j in [2,1,0]]
   D=(b*b-4*a*c)%p
   eps=pow(D,(p-1)//2,p)
   assert (eps==p-1)==(not A.roots()) and a!=0 and eps!=0
   if eps==p-1:proved.add(tri)
   print(p,int(conj),''.join(map(str,tri)),a,b,c,D,eps)
print('irreducible',sorted(proved))
assert len(proved)==4
