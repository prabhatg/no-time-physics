from flint import arb as A,acb as C,ctx
from math import comb,prod
from outer import nodes,weights
from functools import lru_cache
ctx.prec=155
def norm(L,n):
 if n==0:return prod((1+A(j)/L)**(A(t.numerator)/t.denominator) for j,t in zip(nodes,weights))
 a=A(1)/L
 return (1+a)**n/sum(comb(n,k)*a**k for k in range(5))
@lru_cache(None)
def J(L,n,tag):
 # u=1+x²/(1-x)². y=1-x. z=Q²/4.
 P=norm(L,n)
 outer=n==0
 if outer:n=8
 def f(x,an):
  y=1-x;d=x*x+y*y;s=x/L
  b=(y**4-comb(n,2)*s**2*y*y+comb(n,4)*s**4)**2+(n*s*y**3-comb(n,3)*y*s**3)**2
  c=2*P**2*b/(d.sqrt(analytic=an)*(s*s+y*y)**n)
  if outer:
   c=2*P**2/d.sqrt(analytic=an)
   for a,w in zip(nodes,weights):
    c*=(y*y+a*a*s*s).pow(-C(w.numerator)/w.denominator,analytic=an)
  if tag=='trace':return c*y**(2*n-9)*(4+5*y*y/d)
  if tag=='total':return c*y**(2*n-11)*x*x
  if tag=='stress':return c*y**(2*n-11)*x**4/d
  if tag=='high':return c*y**(2*n-13)*x**4
  return c*y**(2*n-9)*x*x/(d+A(tag)*y*y/4)
 v=C.integral(f,0,1,abs_tol=1e-33,rel_tol=1e-33)
 assert v.imag.contains(0) and v.real.rad()<A('1e-10')
 return v.real
def tick(x):return int((x*10**9).floor().unique_fmpz())
def gate(x):
 assert abs(x-1)<A('.01') or abs(x-1)>A('.01')
 return int(abs(x-1)<A('.01'))
