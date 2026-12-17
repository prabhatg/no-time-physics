from flint import arb as R,ctx
from z3 import Reals,SolverFor,sat,unsat
import math
def check(name,out,*hyp):
 s=SolverFor('QF_NRA');s.add(*hyp)
 assert s.check()==out
 print(name,out)
 if out==sat:print(s.model())
x,y,d,a,b,g,p,q,u,w=Reals('x y d a b g p q u w')
check('gauge_with_slope',unsat,x>0,p>0,(-x+p)**2==(x+p)**2)
check('degenerate_offset',sat,x>0,y<0,x+y!=0,a>0,b>0,1-a*x-b*x*x==0,1-a*y-b*y*y==0)
check('link',unsat,a>=0,b>=0,16*d*d+(a*a+b*b)/2<4*d*(a+b))
check('truncated_walls',unsat,p>=0,q>=0,x>=0,w>=0,p<=q+w*x,q<=x,p>(1+w)*x)
check('moving_trace',sat,u>=0,u<1,p==3*(1-u),p==1)
check('network',unsat,d>=99,g>=1,g<=10,p>0,p<6,d<g*p)
check('nonpercolation',sat,p>0,g==0,w==g*p,w==0)
check('zero_bias',unsat,p>0,g>0,d==0,d>=g*p)
def numbers(bits):
 ctx.prec=bits
 M=R('2.435e18');a=R('1.88772118613e-9');b=R('.0174897780892');c=R('8.70407796426e-5')
 G=R(1500)
 L=a/(2*M*M);Q=b/(4*M*M);B=c/(8*a*a*M*M)
 def f(x):return 1-L*x-Q*x**2-B*x**4
 def F(x):return x-L*x*x/2-Q*x**3/3-B*x**5/5
 def root(sign):
  x=R('1180484.28888')
  for j in range(6):
   # Newton correction with midpoint, then explicit root bracket
   x=(x+f(sign*x)/(sign*L+2*Q*x+4*B*x**3)).mid()
  r=R(2)**(30-bits)
  assert f(sign*(x-r))>0 and f(sign*(x+r))<0
  return x+R(0,r)
 v,u=root(1),root(-1)
 S=G**2*R(2).sqrt()*(F(v)-F(-u))
 S0=G**2*R(2).sqrt()*v*8/5
 print('bits',bits)
 def log(msg,*xs):print(msg,*[x.str(11) for x in xs])
 log('v, abs negative root, sigma, ratio-1',v,u,S,S/S0-1)
 Hdom=S/(3*M*M)
 def H(T,g):return (R.pi()**2*g/90).sqrt()*R(T)**2/M
 h10=H('.01',R('10.75'))
 d=R('1e-21')
 log('Hdom, 10MeV floor C1, chosen Hmin,C10',Hdom,h10*S/G**4,d*R('.99')*G**4/(10*S))
 assert d*R('.99')*G**4>10*S*h10 and h10>2*Hdom
 log('nominal Tdom and Tmin GeV',R('.01')*(Hdom/h10).sqrt(),R('.01')*(d*R('.99')*G**4/(10*S*h10)).sqrt())
 for T,g in [('.005','10.75'),('.01','10.75'),('.155','17'),('.155','62')]:
  h=H(T,R(g))
  log('T '+T+' g '+g+' H, fraction A1, delta C10',h,Hdom/h,10*h*S/G**4)
 slope=2*L*v;curv=(4*Q-2*L**2)*v**2
 log('pivot slope and curvature magnitudes',slope,curv)
 assert f(-v*R('.999'))>R('.0039') and u/v<R('1.001')
 for n in (1,3,5,7):
  def bias(y):return (1-(n+1)*y**n+n*y**(n+1))/(2*(n+1))
  lo=bias(-R('.999'));hi=bias(-R('1.001'))
  assert lo>R('.99') and hi<R('1.01')
  force=d*n*R('1.2')**(n-1)*R('2.2')/64
  assert force<R('1e-8')
  log('n '+str(n)+' gap, force bound',lo,hi,force)
  for cutoff in [G,v]:
   z=(cutoff/(4*R.pi()*v))**2
   moment=math.prod(range(1,n,2))*z**((n-1)//2)
   r=d*n*moment/2/slope
   t=d*n*n*moment/2/curv
   log('tadpole, curvature fractions and max delta',r,t,d*R('.01')/r)
   if n==7 and cutoff<G*2:
    assert r<R('.01') and t<R('.01')
    log('max cutoff GeV',cutoff*(R('.01')/r)**(R(1)/6))
   else:assert r>R('.01')
for bits in (128,192):numbers(bits)
