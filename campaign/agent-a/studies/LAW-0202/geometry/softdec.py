from heat import A,tick,gate
from flint import arb_poly as P
N=6144
d=A(N)/6
c=[A(1)]
for n in range(2,N+5,2):c.extend([A(0),c[-1]*d*d/(n*n)])
def deriv(v):return v.derivative()*(1/d)
def mul(u,v):return (u*v).truncate(N)
C=P(c)
D=deriv(C)
E=deriv(D)
F=deriv(E)
H=mul(mul(E,C)-mul(D,D),2*D)
J=mul(mul(F,C)-mul(E,D),C)
print('t,m100,A,B,BoverA,invGa,invGb,pass')
for t in [1,2,4]:
 for m in [100,150,199]:
  M=6*t*t+(A(m)/100)**2
  r=2*t*t/M
  f=t**7/(M*M*M.sqrt())
  a=b=A(0)
  w=f
  for i in range(N):
   if i%2:
    a+=w*H[i]
    b+=w*J[i]
   w*=r*(2*i+5)/(2*d)
  # Taylor coefficients majorized by (n+2)(n+1)/2. Successive ratio bounded.
  g=(3*r)*(N+3)/(N+1)
  assert g<1
  tail=2*f*(N+2)*(N+1)*(3*r)**N/(1-g)
  pad=A(0,tail.upper())
  a+=pad;b+=pad
  assert a>b>0 and tail<A('1e-15')
  print(t,m,*(tick(x) for x in [a,-b,-b/a,4*A.pi()*a,4*A.pi()*b]),gate(b/a),sep=',',flush=True)
