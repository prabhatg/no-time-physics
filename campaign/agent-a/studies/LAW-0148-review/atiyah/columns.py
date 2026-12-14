"""Build the degree-four lifts for all degree-six-compatible variations."""
from data148 import *
import os
from pathlib import Path
M=s.zeros(26,1)
R=s.zeros(26,8)
for row in (Path(os.environ["L149"])/'mixed.dat').read_text().splitlines():
 t,i,j,k,q,r=map(int,row.split())
 if t==1:R[q,i]+=r*A[j]*A[k]/12**3
 if t==0:M[q]+=s.Rational(r,144)*A[j]
# Require exact arithmetic, including zero monomials.
assert not R.has(s.Float)
g=s.eye(26)[:,15]-2*s.eye(26)[:,23]+2*s.eye(26)[:,25]
assert M==g and J*L*g==g and J*L*R==R
if __name__=="__main__":
 with open('columns','w') as f:
  for v in list(K.columnspace())+[L*g]+[(L*R)[:,i] for i in range(8)]:
   m=s.ilcm(*(r.q for r in v))
   print(m,*[int(m*r) for r in v],file=f)
