from flint import arb as A,acb as C,ctx
from z3 import *
from fractions import Fraction as F
ctx.prec=144
s=[64,0,84,0,2];f=[0,64,0,11,0]
xi=[F(23,96),0,F(131,504),0,F(1,6)]
a0=8*A(2).log()/3
def val(Q,j):
 def kernel(v,analytic):
  u=(1-2*v)**2
  h=v*(1-v)*Q
  ret=0
  for i in range(5):
   m=A(2)**(i-1);p=1-4*A(str(xi[i]))
   if not (m+h).real>0:return C('nan')
   l=(1+h/m).log()
   g=(m+h)*l-h
   if j==0:ret+=(s[i]*u+f[i]*(1-2*u))*g
   else:ret+=s[i]*((u/2-p)*g+p*p*Q*l/4)-f[i]*u*g
  return ret
 w=C.integral(kernel,0,1,abs_tol=1e-24,rel_tol=1e-25)
 assert w.imag.contains(0)
 return w.real/a0
def bounds(x):
 v=int((x*10**12).floor().unique_fmpz())
 return (v,v+1)
r=[];print("k=1/n,normalized remainders A and B 1e-12")
for n in (8,4,2,1):
 u,v=[val(1/A(n)**2,j) for j in (0,1)]
 a,b=bounds(u),bounds(v)
 r.append((n,a,b))
 print(n,*a,*b)
for i in range(3):
 n,a,b=r[i];m,c,d=r[i+1]
 print('slope invariant',n,m,c[0]-4*a[1],c[1]-4*a[0],d[0]-4*b[1],d[1]-4*b[0])
def solve(ids,outer):
 X,Y=Reals("X Y")
 z=Solver()
 for j in ids:
  n,a,b=r[j]
  A0,A1=[10**12+X/(n*n)+v for v in a]
  B0,B1=[-10**12+Y/(n*n)+v for v in b]
  if outer:A0,A1,B0,B1=A1,A0,B1,B0
  z.add(A0>=99*10**10,A1<=101*10**10,B0>=-101*10**10,B1<=-99*10**10,100*B1<=-99*A1,100*B0>=-101*A0)
 status=z.check()
 if status==sat and not outer:
  # Fixed rational witness survives every endpoint rounding.
  model=z.model()
  print(ids,'feasible normalized slopes in trillionths',model[X],model[Y])
 return status
for ids in [(0,1),(1,2),(2,3),(1,2,3),(0,1,2,3)]:
 lo=solve(ids,False);hi=solve(ids,True)
 assert lo==hi
 print(ids,lo)
