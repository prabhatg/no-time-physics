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
def tick(v):
 return int((v*10**12).floor().unique_fmpz())
def scale():
 a,b=1,10**14
 while b-a>1:
  m=(a+b)//2
  v=F((A(m)/10**15)**2)
  if v>A('1.01'): b=m
  else:assert v<A('1.01');a=m
 x=A(a)/10**15;y=A(b)/10**15
 assert F(x*x)<A('1.01')<F(y*y)
 return x.union(y)
if __name__=='__main__':
 import sys
 sys.path.insert(0,'..')
 from gravity import root,pair,M
 ctx.prec=320
 for z in (.25,1,4,16,64):
  print(z,'F floor 1e-15',int((F(A(z))*10**15).floor().unique_fmpz()))
 for i in (1,2,4,8,16,32):
  q=A(i);v=2*F(q)-F(2*q)
  print(i,'2Q times propagator drop x1e12',tick(v),'positive KL',v>=1)
  if i==32:assert v<1
 s=scale();k=root(pair,A(1)/20)
 L=s/k
 print('floor 1e-12, k_BD L, k_BD/M for L=.5, L for equality',*[tick(x) for x in [s,2*s/M,L]])
 for n in [128,256,512,1024]:
  ell=(2*A.pi()/3/n).sqrt().sqrt()
  print('n',n,'floor 1e-12 Lmin, max k_BD/k*',tick(ell),tick(L/ell))
 print('min count for equality',int((2*A.pi()/3/L**4).ceil().unique_fmpz()))
