from bath import *
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import z3 as z
x,y,h,w,r,k,p,q,t=z.Reals('x y h w r k p q t')
def test(tag,want,*args):
 s=z.Solver();s.add(*args);assert s.check()==want;print(tag,want)
 if want==z.sat:print(s.model())
test('cap',z.unsat,x>0,y>0,k>=0,w*(y+4*x+k)==x*y,4*w>=y)
test('passive',z.unsat,x>0,y>0,r*(x*x+y*y)==x,r<0)
test('stored_charge',z.sat,x>0,w>0,p==x*(w-2*y),w*p<0)
test('charge_free',z.unsat,x>0,w>0,y==0,p==x*(w-2*y),w*p<0)
test('DC_match_AC_split',z.sat,x>0,y>0,k>0,x==1,y==1,k==2,x/(x+y)==k/(k+k),(x*(x+y)+1)/((x+y)**2+1)!=(2*k*k+1)/(4*k*k+1))
test('pure_noise_zero',z.unsat,x==0,p==x*k,q==r*x,p+q!=0)
test('fluctuation',z.unsat,x>0,y>0,r>0,k*(x*x+y*y)==2*t*x,p*(x*x+y*y)==x,k!=2*t*p)
test('finite_source_flip',z.sat,r==3,p==2,x==1,q==0,(r+p*y)**2<(x*y+q)**2)
mass=np.array([.0022,.0047,.093])
def conduct(T,c,bare):
 if c==0 or bare==0:return 0.
 z0=bare*T**3/2
 return 1/(1/z0+4*np.sum(1/mass**2)/(T*c))
def run(c,mode=0,bare=.01,tol=1e-10):
 b=cooling(mode);end=brentq(lambda a:b(a)[0]-4,0,b.x[-1])
 def ode(n,y):
  T,H,g,Y,a,_=b(n);yp,ap=b(n,1)[3:5]
  R=np.hypot(chi+a,Y);speed=(Y*ap-(chi+a)*yp)/R**2
  G=conduct(T,c,bare)
  m=.2825*(a*Y/R-G*H*speed)/(v*H)**2
  x=y.reshape(2,2,2)
  return np.array([[a1[1],i*m*a1[0]-g*a1[1]] for i,a1 in zip([1,-1],x)]).ravel()
 sol=solve_ivp(ode,(0,end),np.stack([np.eye(2)]*2).ravel(),method='DOP853',rtol=tol,atol=tol/10,max_step=tol**.2)
 assert sol.success
 return sol.y[:,-1].reshape(2,2,2)
def numbers(*a):print(*['%.10g'%v for v in a])
print('c k_eff8 k_eff4 plus minus slopeplus slopeminus initialSlopeCoeffPlus Minus normError')
for c in [0,.01,1,10,1e3,1e4,1e5,1e6,np.inf]:
 u=run(c,tol=1e-8);a=run(c);err=np.max(abs(a-u))
 numbers(c,2*conduct(8,c,.01)/8**3,2*conduct(4,c,.01)/4**3,*a[:,0,0],*a[:,1,0],*a[:,0,1],err)
 assert err<1e-5
B=cooling(0);T,H,g,Y,a,_=B(0)
G=conduct(T,1,.01)
lam=mass**2/T
kick=2*G*T/(lam[0]*v*v*H)*.2825
Z=run(1)
a,b=Z[:,0,0];p,q=Z[:,0,1]
roots=sorted([(b-a)/(kick*(p+q)),(-b-a)/(kick*(p-q))])
print('impulseFactor_nOverT3 thresholdsEquatingMagnitudes')
numbers(kick,*roots)
print('charge plus minus energyFraction deltaPsiPrime rmsRatioToEquilibrium')
for n in [*roots,sum(roots)/2,-1e-5,0,1e-5]:
 numbers(n,a+kick*n*p,b-kick*n*q,n*n*T**4/(6*(M*H)**2),kick*n*v*v/(.2825*f*f),abs(n)*(T/H)**1.5)
print('separationMax_12H_massFlip')
numbers(12*H/(.01*min(lam)))
print('omegaOverT realK imaginaryK fluctuationCheckRatio')
for om in [0,12*H,lam[0],lam[1],lam[2],T*.01]:
 K=1/(2/(.01*T**3)+np.sum(4/T**2/(lam+1j*om)))
 F=abs(K)**2*(2/(.01*T**3)+np.sum(4/T**2*lam/(lam**2+om**2)))
 numbers(om/T,2*K.real/T**3,2*K.imag/T**3,F/K.real)
 assert abs(F/K.real-1)<1e-12
# Independent matrix pulse check, B=λ diagonal plus rank-one anomaly mixing
A=np.diag(lam)+4*(.01*T**3/2)/T**2*np.ones((3,3))
ev,U=np.linalg.eigh(A)
print('microtime_minLambda impulsePerN analytical difference')
exact=-2*G/(lam[0]*T*T)
for length in [0.01,1,20,40]:
 integral=U@(-np.expm1(-ev*length/lam[0])/ev*U[0])
 gain=-.01*T*sum(integral)
 numbers(length,gain,exact,gain-exact)
assert abs(gain-exact)<1e-8
