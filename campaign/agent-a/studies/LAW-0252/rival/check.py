from z3 import Reals,Solver,unsat,sat
from flint import arb as A,ctx
x,y,b,d,r,k,u,z=Reals('x y b d r k u z')
def query(name,want,*args):
 s=Solver();s.add(*args);got=s.check();assert got==want;print(name,got)
query('matched',unsat,r>0,d*d==b*b,d*d-b*b>r)
query('convex',unsat,y>0,b>=0,r>0,r+2*b>=1,y*((r+2*b-1)+(r+b)*y)<=0)
query('monotone',unsat,z>=1,u>=-2*k,k>=0,k*(z-1)**2+(u+2*k)*z<0)
query('small_y',unsat,y>=0,y*1000<=1,(1+y)**2*(1+1000*y)**2>401/100)
query('large_y',unsat,y>=0,y*1000>=1,1000*(1+y)>501*(1+1000*y))
query('unstable',sat,r*100000==99999,d*d+b*b==1,d*d-b*b>r)
query('heavy',sat,b==0,d==1,r*100000==99999,y==200,1/(1+y)+r*y/(1+1000*y)<.01)
for ctx.prec in [128,192]:
 R=A('1.2')*A('106.75')*A.pi()**2*170**4/30
 L=A(10000);h=(2*R).sqrt()/L;r=A('.99999')
 eps=A(2).sqrt()*1500**2/(2*A('.0025')*A('2.435e18')*h)
 assert eps<A('1e-11')
 B=A('.000005');x=A('1e-5');g=A('.8');D=A('1.001')
 T=A(0)
 for i in range(21):
  if i<12:
   assert x**2<A('.001');F=490*x**3
  else:
   assert x**2>A('.001');F=A('.00001')*x
  T+=g*x/F+1/g
  x*=2
 assert x>A(200).sqrt()
 assert 2*999*r/A('4.01')-3*B>490
 assert r*(1-A('.501')**2)/201**2-B>A('1e-5')
 assert T<A('2.4e7') and eps*T*D<B.sqrt() and 1+eps*T*203*B.sqrt()<D
 W=4*eps*T*D*B.sqrt()
 assert W<A('.000003')
 assert D**2+201*B< A('1.004')
 speed=A('1.01')
 assert 1+A('1e-10')+W<speed**2
 vmax=speed*(-g*(A(200).sqrt()-7)/speed).exp()+D**2/(343*g)
 loss=D**2/201+201*B+A('.001')+vmax**2
 assert loss<A('.01')
 print('bits R h eps T W vmax fraction_lower',ctx.prec,*[v.str(9) for v in (R,h,eps,T,W,vmax,1-loss-W-A('1e-9'))])
 for b in ['0','.000001','.0001','.055']:
  q=A(b);print('magnetic',b,'rise',(1-2*q-r).str(8),'frozen residual y200',((1-q)/201+q*201+r*200/200001).str(8))
