"""Continuum matrix elements before and after eliminating the coupled modes."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from refined import *
from functools import lru_cache
N=A(17)/16
def out(label,*xs):
 assert all(v.rad()<A("2e-8")*(1+abs(v)) for v in xs)
 print(label,*[v.str(11,radius=False) for v in xs])
def check(x,y):
 assert x.overlaps(y) and abs(x-y)<A('1e-8'),(x,y)
def integral(fn):
 # dσ=δ/Z fJ(t) dt/t, by independent beta and rapidity quadratures
 val=calc(us,lambda t,T,J: J/t*fn(t))
 for n,r,U in endpoints:
  end=((U/a).sqrt()+((U-a)/a).sqrt()).log()
  def F(u,ana):
   c=u.cosh()
   if not c.real>0:return C('nan')
   t=a*c*c
   if not t.real>0:return C('nan')
   return 4*n*r*(u.sinh()/c)**2*fn(t)
  q=C.integral(F,0,end,rel_tol=1e-21,abs_tol=1e-21)
  assert q.imag.contains(0)
  val+=q.real
 return delta*val/target
@lru_cache(None)
def fields(q0):
 q=A(q0)
 if q>0:
  p=calc(us,lambda t,T,J:J/(t+q))
  for n,r,U in endpoints:
   b=(1-a/U).sqrt();c=(1+a/q).sqrt()
   p+=4*n*r*(b.atanh()-c*(b/c).atanh())
  z=delta*p/target
 else:z=delta
 l=1/(q+A(1)/4);h=1/(q+1)
 tree=l+h/16
 den=1-q*tree*(delta-z)
 assert den>0
 u=l/den;v=h/(4*den)
 return u,v,u+v/4,z
def compare(q0,r0,direct=False):
 q=A(q0);r=A(r0)
 a,b,d,z=fields(q0);c,f,e,y=fields(r0)
 F=(r*y-q*z)/(r-q)
 G=(z-y)/(r-q)
 if direct:
  check(F,integral(lambda t:t*t/((q+t)*(r+t))))
  check(G,integral(lambda t:t/((q+t)*(r+t))))
 perp=(b-a/4)*(f-c/4)/N
 K=perp+d*e*F
 H=a*c/4+b*f+q*r*d*e*G
 X=d*e*(2*delta-z-y)
 check(q*K+H,e);check(r*K+H,d)
 check(K,(d-e)/(r-q))
 assert K>0 and H>0 and X>0
 return K,H,X
def run():
 print('relative formulas checked against full channel integrals')
 check(integral(lambda t:1),delta)
 m1=integral(lambda t:t)
 contact=N/(A(5)/17+N*m1)
 out('moment contact',m1,contact)
 print('Q D z/Z D/Dtree')
 for q0 in ['0','.25','1','4','16']:
  a,b,d,z=fields(q0)
  assert d>contact
  q=A(q0)
  out(q0,d,z,d/(1/(q+A('.25'))+1/(16*(q+1))))
 print('Q R A H omittedMixedFractionOverA TT')
 for q,r in [('.25','1'),('1','4'),('4','16')]:
  K,H,X=compare(q,r,(q=='1'))
  out(q+' '+r,K,H,X/K,2*A(q)*A(r)*K/(A(q)+A(r)))
  assert X>K/100
if __name__=='__main__':run()
