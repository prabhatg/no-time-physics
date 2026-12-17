"""Independent evaluation using the Mellin expansion, summing even and odd powers together."""
from flint import arb as A, ctx
from math import factorial
ctx.prec=320
C=A.pi()/24
h=4/A(6).sqrt()
def coef(j):
 a=A(j+2)/2
 b=A.pi()*h/2*a.gamma()/C**a/factorial(j)/factorial(j+1)
 p=1-9*a+8*a*(a+1)-4*a*(a+1)*(a+2)/3
 d=-9+8*(2*a+1)-4*(3*a*a+6*a+2)/3
 return b*p/2,b/4*(p*(a.digamma()-C.log()-2*((A(j+1)).digamma()+A(j+2).digamma()))+d)
coeff=[coef(j) for j in range(2,162)]
def bound(j):
 a=A(j+2)/2
 return 1000*a**4*16**j*a.gamma()/C**a/factorial(j)/factorial(j+1)
tail=2*(bound(162)+bound(163))
assert tail<A('1e-95')
def F(z):
 assert z>A('1e-24') and z<=64,z
 w=z/4
 x=y=A(0)
 for a,b in reversed(coeff):
  x=x*w+a;y=y*w+b
 g=z-w*w*(x*w.log()+y)+A(0,tail)
 assert g>0
 return z/g
