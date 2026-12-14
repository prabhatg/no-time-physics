"""Change only one hidden projection slope. Evaluate stationarity on the tested shear."""
from ast import literal_eval
from itertools import combinations as choose
from flint import nmod_poly as poly
import csv
rows=list(csv.DictReader(open('hidden.csv')))
log=open('hidden.log').read().splitlines()
pairs=list(choose(range(4),2))
for p in [10009,10039]:
 i=next(i for i,v in enumerate(log) if v.startswith(str(p)+' empty'))
 matrices=[literal_eval(log[i+2+k].split('raw ')[1]) for k in range(2)]
 for r in rows:
  if int(r['p'])!=p:continue
  tri=tuple(int(r[k]) for k in 'ijk')
  idx=[pairs.index(pair) for pair in choose(tri,2)]
  u=[poly([1],p),poly([0,1],p),poly([1],p)]
  A,B=[sum((H[a][b]*u[j]*u[k] for j,a in enumerate(idx) for k,b in enumerate(idx)),poly([],p)) for H in matrices]
  assert int(A(1))==int(r['linear']) and int(B(1))==int(r['quadratic'])
  print(p,tri,'L',A,'Q',B,'gcd',A.gcd(B))
  assert A.degree()==2 and A.gcd(A.derivative())==1 and A.gcd(B)==1 and int(A[0])
