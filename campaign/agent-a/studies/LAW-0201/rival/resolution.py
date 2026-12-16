from fractions import Fraction as R
from math import prod
from csv import reader
Z,A,B,C=zip(*(tuple(map(R,r)) for r in list(reader(open('spectra.csv')))[1:]))
z0=-64
X=[R(0),R(1,4),R(1),-R(9,16),-R(39601,40000),R(1,64),R(1,16)]
def val(v):return sum(a/(x-z0) for a,x in zip(v,Z))
def D(x):return prod(x+j for j in X)*(x-z0)
delta=(val(B)-val(A))/(2*val(C))
def solve(H):
 H=[list(row) for row in H]
 for j in range(len(H)):
  p=H[j][j]
  assert p>0
  H[j]=[x/p for x in H[j]]
  for k in range(len(H)):
   if j==k:continue
   H[k]=[x-H[k][j]*y for x,y in zip(H[k],H[j])]
 return [-row[-1] for row in H]+[R(1)]
def extremum(sign,e):
 s=min(e,delta)
 if s==delta:return sum(A if sign<0 else B)
 weight=(1+sign*s/delta)/2
 v=[u*(1-weight)+w*weight for u,w in zip(A,B)]
 assert val(v)==val(C)*(1+sign*s)
 n=4 if sign<0 else 3
 h=lambda z:R(1) if sign<0 else (z-1)*(16-z)
 m=[sum(u*h(z)*z**j/D(z) for u,z in zip(v,Z)) for j in range(2*n+1)]
 poly=solve([[m[i+j] for j in range(n+1)] for i in range(n)])
 p=lambda z:sum(c*z**i for i,c in enumerate(poly))
 assert all(sum(poly[i]*m[i+k] for i in range(n+1))==0 for k in range(n))
 # T=D+sign*h*p², sign derivative on eighth reading
 slope=sign*h(z0)*p(z0)**2/prod(z0+j for j in X)
 assert slope>0
 return sum(v)+sign*sum(u*h(z)*p(z)**2/D(z) for u,z in zip(v,Z))
unit=10**8
print('endpoint relative spread half-width',int(delta*unit))
for gate in [R(101,100),R(101,99)]:
 def passes(i):
  e=R(i,unit)
  return extremum(1,e)<=gate*extremum(-1,e)
 low=0;high=unit//100
 assert passes(low) and not passes(high)
 while low+1<high:
  v=(low+high)//2
  if passes(v):low=v
  else:high=v
 print('target last passing first failing',gate,low,high)
