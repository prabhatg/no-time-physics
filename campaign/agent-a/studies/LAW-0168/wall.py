from flint import ctx,arb as A
from fractions import Fraction as Q
from math import ceil
import sympy as s
ctx.prec=200
v,u=s.symbols('v u',positive=True)
drag=s.integrate(u**2*((1-u*v)**-4-(1+u*v)**-4),(u,0,1))*(1-v*v)**2
assert s.factor(drag-2*v*(v**2+3)/(3*(1-v**2)))==0
def root(fun,lo,hi,it=150):
 assert fun(A(lo))<0 and fun(A(hi))>0
 a,b=A(lo),A(hi)
 for _ in range(it):
  c=(a+b)/2
  if fun(c)>0:b=c
  else:assert fun(c)<0;a=c
 return a.union(b)
def speed(d,r):
 return root(lambda v:2*r*v*(v*v+3)-3*d*(1-v*v),0,1)
def show(*xs):
 print(' '.join(x.str(6) if isinstance(x,A) else str(x) for x in xs))
H=A('2.2e-18')*A('6.582119569e-16')
M=A('2.435e27')
rho=3*(M*H)**2
D=A('.69991')
bath=A('1e-6')
pi=A.pi()
show('rho,eV4; thinning per mark; temperature eV',rho,(H/M)**4,(30*rho*bath/pi**2).sqrt().sqrt())
need=ceil((Q('.69991')*Q('.0203393')*100000)**2)
print('EdS sufficient N',need)
for b in (D,D/100,D/100000):
 warm=bath+b*A('.0607880866')
 show('b entropy ratio',b,(warm/bath)**A('.75'))
 for n in (1,4096,need):
  de=b*rho/n
  B=root(lambda x:x+x.log()-(pi**2*de/(6*H**4)).log(),100,400)
  R=(6*B/(pi**2*de)).sqrt().sqrt()
  d=b/(n*bath)
  r=A('1e-18')
  V=speed(d,r)
  G=1/(1-V**2).sqrt()
  flow=lambda y:3*y/(2+3*y)
  show('N B HR sigma_eV3',n,B,H*R,de*R/3)
  show('1-v early, today, gamma, HRgamma, v(perfect,today)',1-speed(d/1100**4,r),1-V,G,H*R*G,speed(d,A(1)))
  show('delta, u, u(warm), 1+3delta',d,flow(d),flow(b/n/warm),1+3*d)
  assert H*R*G<A('1e-15') and G< A('1e12')
