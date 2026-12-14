"""Search (1,1) graphs. Every unit-Jacobian solution lifts."""
from bench import *
from geometry import v,w
from sympy import Matrix, symbols, Poly,expand,primerange
from math import prod
from functools import lru_cache
import csv
A,B,G,H,I,J,K,U,T,S=symbols('A B G H I J K U T S')
var=A,B,G,H,I,J,K
Z=(U,T,A*U+B*T,U+G*T,H*U+I*T,J*U+K*T)
def sub(pol):
 return sum(t*prod(Z[j] for j in m) for m,t in pol.items())
def coeff(F,n):
 q=Poly(F,U,T)
 return [q.coeff_monomial(U**(n-i)*T**i) for i in range(n+1)]
P=shape(w)
R=Matrix(coeff(sub(P),6))
DR=R.jacobian(var)
def D(x,y):
 vv=v[:]
 for j,s in [(2,x),(8,y)]:
  for i in range(3):vv[j+i]+=s
 return Matrix([coeff(sub(a),1)+coeff(sub(b),3) for a,b in monad(vv)]).T
M=D(S,0);Mc=D(S,S)
def graphs(p):
 mats=list(product(range(p),repeat=2))
 @lru_cache(None)
 def fibre(L):
  data={}
  for m,t in P.items():
   key=tuple(i-3 for i in m[3:])
   data[key]=(data.get(key,0)+t*prod(L[j] for j in m[:3]))%p
  pts=[(1,*y) for y in mats]+[(0,1,x) for x in range(p)]+[(0,0,1)]
  return {pt for pt in pts if sum(t*pt[i]*pt[j]*pt[k] for (i,j,k),t in data.items())%p==0}
 def normalize(y):
  z=pow(next(i for i in y if i),-1,p)
  return tuple(i*z%p for i in y)
 for a,b in mats:
  for y0 in sorted(fibre((1,0,a))):
   if y0[0]!=1:continue
   for y1 in sorted(fibre((0,1,b))):
    if y0==y1:continue
    for r in range(1,p):
     l=tuple(s*r%p for s in y1)
     if all(normalize(tuple((y0[i]+t*l[i])%p for i in range(3))) in fibre((1,t,(a+b*t)%p)) for t in range(1,min(6,p))):
      yield (a,b,l[0],y0[1],l[1],y0[2],l[2])
def evaluate(point,p):
 args=dict(zip(var,point))
 if any(int(z)%p for z in R.xreplace(args)):return None
 jac=int(DR.xreplace(args).det())%p
 f=Poly(M.xreplace(args).det(method='domain-ge'),S)
 g=Poly(Mc.xreplace(args).det(method='domain-ge'),S)
 assert f.degree()<=2 and g.as_expr()==f.nth(0)
 return [jac]+[int(f.nth(j))%p for j in range(3)]
def search():
 with open('graphs.csv','w',newline='') as file:
  wr=csv.writer(file,lineterminator='\n')
  wr.writerow('prime A B G H I J K jac constant linear quadratic'.split())
  for p in primerange(5,102):
   n=0
   for pt in graphs(p):
    out=evaluate(pt,p)
    if out is None:continue
    wr.writerow([p,*pt,*out]);n+=1
    if all(out):
     print('first unit graph',p,pt,out,'curve number',n,flush=True)
     args=dict(zip(var,pt))
     print('integer representatives before reduction',int(DR.xreplace(args).det()),expand(M.xreplace(args).det(method='domain-ge')))
     return
   print('prime',p,'solutions in chart',n,flush=True)
 raise RuntimeError('no witness')
if __name__=='__main__':search()
