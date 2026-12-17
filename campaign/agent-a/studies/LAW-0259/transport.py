from bath import *
from flint import arb as A,ctx
import z3 as z
import scipy.optimize as so
k,u,w,q,j=z.Reals('k u w q j')
def check(name,want,*args):
 s=z.Solver();s.add(*args);assert s.check()==want;print(name,want)
check('dissipation',z.unsat,q>=0,w*(-q*(w+j*u))+u*(-j*q*(w+j*u))>0)
check('growing_component',z.sat,q>0,u>0,w>0,j<0,-u*j*q*(w+j*u)>0)
check('flip',z.sat,k>0,w>0,q>0,q*w>k)
check('orthogonal',z.unsat,w+j*u==0,k>0,q*(w+j*u)**2>=k)
for ctx.prec in [128,224]:
 for mode in [-1,0,1]:
  b=cooling(mode)
  for T in [8,7,6,5,4,3]:
   n=so.brentq(lambda n:b(n)[0]-T,0,b.x[-1])
   # Rounded local values plus one part per thousand, independent
   def box(x):return A(float(x),abs(float(x))*.001)
   t,H,g,Y,a,_=map(box,b(n));yp,ap=map(box,b(n,1)[3:5])
   X=A('.0755')**4+a;R=(X**2+Y**2).sqrt()
   w=(Y*ap-X*yp)/R**2
   crit=2*a*Y/(R*H*t**3*w)
   print(ctx.prec,mode,T,'speed kCrit',w.str(8),crit.str(9))
   assert w>0 and crit>0
