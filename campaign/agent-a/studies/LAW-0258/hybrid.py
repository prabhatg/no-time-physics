import numpy as np, os, sys
from flint import arb as A,ctx
from scipy.optimize import brentq,minimize_scalar
from scipy.integrate import quad
from math import cos,sin,pi,hypot,sqrt,atan,log
import z3 as z
x,y,a,b,c,s,t,h=z.Reals('x y a b c s t h')
def test(tag,want,*args):
 q=z.Solver();q.add(*args);assert q.check()==want;print(tag,want)
 if want==z.sat:print(q.model())
test('adjacent',z.unsat,x<1,x==a*c+b*s,a*a+b*b==1,c*c+s*s==1,1-(a+c)/2<=(1-x)/8)
test('relative',z.sat,a==1,c==1,x!=1,x>=-1,x<=1)
test('angle_bound',z.unsat,x>=0,x<=2,y<=x/4,y>=x/2,x>0)
test('tension',z.unsat,x>=0,y>=0,a>=0,b>=0,(a*a+b*b)*(x*x+y*y)<(a*x+b*y)**2)
test('plasma_mirror',z.sat,x*x+y*y==1,y!=0,x>0,a==x*x,b==(-x)*(-x),a==b)
test('screen_conflict',z.unsat,a>=0,a>=.0088,a<=.0054)
for ctx.prec in (160,256):
 M=A('2.435e18');p=A('.938272');f=(M*p).sqrt();v=A('1180484.28888');G=A(1500);chi=A('.0755','.0005')**4
 d=A('.005');l=A('1.88772118613e-9')*v/(2*M*M)
 sig=A('6.01004481e12');piA=A.pi()
 q=(G/(4*piA*v))**2
 floor=(10*sig*(piA*piA*A('10.75')/90).sqrt()*A('1e-4')/M/chi).sqrt()
 ceiling=A('.01')*2*l*G**4/(105*q**3*chi)
 # 1-cos u <= u²/2. Necessary condition for 10MeV with largest delay.
 assert floor>A('.0088') and ceiling<A('.0054')
 # |Y|/chi pin on plateau -> sin near -1.  1 - cos <= d²/2 for small d.
 # Circle fixed-radius reduced kinetic problem
 S=2*piA*v*(chi/2).sqrt()*d
 lo=S*(1-d*d/24);hi=S*A(2).sqrt()
 assert lo>140 and hi<225 and hi/sig<A('1e-8')
 def show(tag,*xs):print(ctx.prec,tag,*(i.str(12) for i in xs))
 show('delta_required_and_shell_cap',floor,ceiling)
 show('lower_endpoint_upper_endpoint_ratio',lo.lower(),hi.upper(),(hi/sig).upper())
 # chiral path fixed to theta=-D/2, factor <= sqrt(1+(fd*7.5/(2v))²)
 show('tracking_cost_factor_max', (1+(f*d*A('7.5')/(2*v))**2).sqrt())
 show('slope_ratio_for_n12',105*q**3*chi*(12*v/f)/(2*l*G**4))
 # radial adjustment inequality |r^8-1| <= 8*2^7*l/(1.9) * (1-cos)
 assert 8*128*l/A('1.9')<A('1e-35')
 # CP offset of harmonic spurion at r=1 vanishes in an isotropic Gaussian.
 show('thermal_Delta',A(4)/7*(A('10.75')/A('106.75'))**(A(4)/3))
f=sqrt(2.435e18*.938272);v=1180484.28888;chi=.0755**4;d=.005;M=2.435e18
K=lambda a:1-(cos(7*a)+cos(8*a))/2
J=lambda a:(7*sin(7*a)+8*sin(8*a))/2
def roots(fun,end=pi):
 grid=np.linspace(0,end,2001)
 return [brentq(fun,a,b) for a,b in zip(grid,grid[1:]) if fun(a)*fun(b)<0]
extrema=roots(J)
for j in extrema:print('critical %.10g %.10g'%(j,K(j)))
km=max(K(a) for a in extrema)
def tension(r):
 # trial theta=-r D, include arc length
 def integrand(a):
  u=d*K(a)
  return 2*sqrt(chi)*hypot(sin(r*u/2),sin((1-r)*u/2))*hypot(v,f*r*d*J(a))
 return 2*quad(integrand,0,pi,epsabs=1e-9,points=extrema)[0]
fit=minimize_scalar(tension,bounds=(0,.5),method='bounded')
print('frozen tracking trialFraction trialTension',*['%.12g'%x for x in [tension(0),tension(.5),fit.x,fit.fun]])
sys.path.insert(0,os.path.abspath('eos'));os.chdir('eos')
from eos import bath
tr,_,E,_=bath()
def state(T):
 H=sqrt(E(T)/3)/M;Y=f/M/sqrt(6)*tr(E(T));ang=atan(Y/chi);z=ang/d
 # Frozen θ trial relative to minima at high/low temperature is not a lower bound on force
 scale=chi/(1+(T/.155)**8)
 force=2*pi*v*d*sqrt(scale)
 return (T,Y/chi,z,len(roots(lambda a:K(a)-z,2*pi)),force/(pi*v*v*log(10.78195/H)*H))
print('T_GeV YoverChi preferredK interiorRoots referenceForceRatio')
for T in (.01,.05,.1,.155,.5,1,2,4,6,8,10,15,20,40):print(*['%.10g'%x for x in state(T)])
print('saturation %.12g referenceCrossing %.12g'%(brentq(lambda t:state(t)[2]-km,1,40),brentq(lambda t:state(t)[4]-1,1,40)))
