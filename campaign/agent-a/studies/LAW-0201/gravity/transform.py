"""Compare tensor and photon moment transformations at the same scale."""
from flint import arb as A,acb as C,ctx
ctx.prec=128
def tick(x):
 k=(x*10**8).floor().unique_fmpz()
 assert k is not None
 return int(k)
def mean(L,p,n):
 u=A(3)/2;v=p+n-1
 return u.gamma()*v.gamma()/(u+v).gamma()*(1-A(1)/L**2).hypgeom_2f1(p,u,u+v)
for L in (8,16,64):
 for pp in (5,6,8):
  p=A(pp)/4
  j0=mean(L,p,0)
  Z=mean(L,p,1)/(8*A.pi()**2)
  limit=j0/(2*A.pi()**2)
  assert Z>0 and limit>0 and 2*A.pi()*limit>0
  # z=1. R3 and R1 moments via the alternating expansion.
  blocks=[(-1)**(n+1)*mean(L,p,n)/(4**n*j0*(2*n+1)) for n in range(1,29)]
  x=sum(blocks)+A(0,abs(blocks[-1]))
  assert 0<x<1
  # Different evaluator for Euclidean X(1) from the frequency integral.
  # v=1+L²t² then t=r^-2 on the second panel.
  def panel(t,ana,high):
   if high:
    u=t**4;v=L**2+u
    f=4*L**3*t**(pp-5)/(v.sqrt(analytic=ana)*(1+u).pow(p,analytic=ana))
    arg=u/(4*v)
   else:
    v=1+L*L*t*t
    f=2*L**3*t*t/(v.sqrt(analytic=ana)*(1+t*t).pow(p,analytic=ana))
    arg=1/(4*v)
   # polynomial with exact rational coefficients, tail bounded on real path.
   z=C(0)
   for i in range(20,0,-1):z=arg*(C(1)/(2*i+1)-z)
   return f*z
  q=sum(C.integral(lambda t,b: panel(t,b,h),0,1,abs_tol=1e-19,rel_tol=1e-19) for h in (False,True))
  assert q.imag.contains(0) and abs(q.real/j0-x)<1/(A(4)**21*43)
  print(L,pp,tick(Z),tick(limit),tick(x),tick((1-x)*limit/16))
