"""Rational interval scoring, elementary functions certified by series remainders."""
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
 from data.audit import F,I,Ti,Pt,E,Fe,SiO,eta,Cs,est,alpha,kc,kq,charges_effect,sqrt
import z3 as z
def show(label,x,n=12):
 if not isinstance(x,I):x=I(x)
 print(label,x.outer(n))
def atan(x):
 a=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(20))
 return I(a,a+x**41/41)
pi=16*atan(F(1,5))-4*atan(F(1,239))
show('pi',pi,22)
def compact(q):
 n=10**22
 return I(F(q.lo*n//1,n),F(-((-q.hi*n)//1),n))
pi=compact(pi)
def root(a):return sqrt(a)
def atanh(a):
 assert 0<=a.lo<=a.hi<1
 def terms(q):
  s=F(0)
  for k in reversed(range(180)):s=F(1,2*k+1)+q*q*s
  return q*s
 return compact(I(terms(a.lo),terms(a.hi)+a.hi**361/361/(1-a.hi**2)))
m=F(3,10);L=1-m;H=F(7,10**11);b=F(1,20);cp=F(9,13400)
def integ(a):
 # primitives of H0 dt and H0 a^3 dt, zero at a=0
 w=m+L*a**3
 J=2*atanh(sqrt(I(L*a**3/w)))/(3*sqrt(I(L)))
 return compact(J),compact((sqrt(I(a**3*w))-F(3,2)*m*J)/(3*L))
def ratio(r):return F('0.9537')*r+cp
def force(q,r):return charges_effect(q,r)
def score(r,x,source=E):
 earth=force(source,r)
 p,t=force(Pt,r),force(Ti,r)
 return x*earth*(t-p)/(1+x*earth*(t+p)/2)
def cap(r):
 p,t=force(Pt,r),force(Ti,r);a=force(E,r)
 k=a*(t-p);h=a*(t+p)/2
 lim=eta.hi if k.lo>0 else eta.lo
 return root(I(lim)/(k-lim*h))
print('step calibration per 1e-18/yr, alpha',est)
for name,r in [('universal',137*pi/12),('triplet',137*pi/3),('aligned',I(0))]:
 print(name)
 mu=ratio(r);cs=kc+mu+kq*r
 dm=cap(r)
 fmin=(I(est)*F('1e-18')/(dm*H))
 show('bare R',r);show('corrected R',mu);show('Xq/A',-r);show('Cs',cs*est)
 show('limit d_e',dm,17);show('minimum Omega_kin at plug-in',fmin*fmin/3,15)
 print('central transfer accepted',cs*est in Cs)
 assert (cs*est in Cs)==(name!='triplet')
 if name=='triplet':assert 3*F('0.75')<fmin.lo**2<3
 if name=='universal':assert 3*F('0.01')<fmin.lo**2<3
N=4*137*pi/9
show('N',N)
assert (N*L*F(1,100)**3).lo>cp*b and (N*L*F(6,1000)**3).hi<cp*b
print("comoving force positive after start, zero between 0.006 and 0.01")
for a in (F('0.01'),F('0.1')):
 J0,K0=integ(F(1));Ji,Ki=integ(a)
 J=J0-Ji;K=K0-Ki
 print('start',a);show('time',J);show('integral',K)
 G=F(3,2)*(N*L*K-cp*b*J)
 show('G',G)
 x=I(est)*F('1e-18')/(H*G)
 d=root(x)
 speed=G*d*H
 show('d^2',x,22);show('d',d,15);show('velocity per year',speed,21)
 show('Omega kin',G*G*x/3,18);show('one plus w',2*G*G*x/(3*L),18)
 show('m²/H² exponential linearized I_h',F(3,2)*L*N*N*x,16)
 show('mu',est*cp);show('Xq',0);show('E3/Cs',(kc+cp)*est)
 assert G.lo>0 and (kc+cp)*est in Cs
 for label,source in [('E',E),('Fe',Fe),('silica',SiO)]:
  y=score(0,x,source)
  show('eta '+label,y,26);assert y in eta
 # calibration range with nonnegative rate, no other free slopes
 xhi=I(alpha.hi)*F('1e-18')/(H*G)
 assert score(0,xhi) in eta and ((kc+cp)*alpha.hi) in Cs
 show('max d',root(xhi),15);show('max speed',G*root(xhi)*H,21)
 show('eta at high rate',score(0,xhi),25)
 # vary ratio, same optical coupling held fixed, not recalibrated
 for r in [F(-1),F(-1,100),F(-1,1000),F(1,1000),F(1,100),F(1)]:
  y=score(r,x)
  show('sensitivity r='+str(r),y,25)
  print('eta accepted',y in eta)
 assert score(1,x) not in eta
 print('responses reversed, vacuum absent',-G.lo<0,-cp*b*J.lo<0)
 assert G.hi**2*x.hi/3<F('1e-5')
# identifiability rivals
q,v,h,c,d,m=z.Reals('q v h c d m')
def check(name,expected,*args):
 s=z.Solver();s.add(*args)
 stat=s.check();print(name,stat)
 assert stat==expected
check('retarded sign',z.unsat,q>0,c<=0,q==c*d*d)
check('free momentum changes sign',z.sat,q>0,c<0,q==c*d*d+h*d)
check('no drift no fifth force retarded',z.unsat,q==0,q==c*d*d,c>0,d!=0)
check('positive response zero force rival',z.sat,d*v>0,m==0,h==0)
check('dilaton plus triplet cancellation',z.unsat,c+d==0,8*c+2*d==0,c!=0)
