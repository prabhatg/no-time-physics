import z3 as z
from flint import arb as A,ctx
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from math import exp
def test(tag,goal,*cond):
 s=z.Solver();s.add(*cond)
 assert s.check()==goal
 print(tag,goal)
 if goal==z.sat:print(s.model())
a,b,c,d,r,x,y,p,q,k=z.Reals('a b c d r x y p q k')
test('one_wall',z.unsat,x*x+y*y==1,k>0,k*(1-x)**2==0,z.Or(x!=1,y!=0))
test('two_wall',z.sat,x*x+y*y==1,y==0,x<0)
test('shifted_radial',z.sat,a>0,b>0,c>0,a+b+c==1,r>1,-a*r+b*r*r+c*r**4==1)
test('radial_degeneracy',z.unsat,q>0,p>0,a>0,b>0,x>0,q*x==1,p*x==1,p!=q)
test('single_relaxes',z.unsat,a>0,r>=0,r*r==a*a,r!=a)
test('residual',z.unsat,a>0,b>0,c<1,r>=0,r*r==(a+b)**2-2*a*b*(1-c),r>=a+b)
test('threshold',z.sat,a>0,b>0,a!=b,a+b==2,c>0,c<1,r>=0,r*r==(a+b)**2-2*a*b*(1-c),r*r>2+2*c)
test('pressure_ratio',z.unsat,a>0,p>0,r==2*a*(1-c),p==2*a,q==p*(1-c),q!=r)
test('flat_ratio',z.sat,a>0,b>0,p==1,q>1,b*q**8==a,p**8==a)
test('entropy',z.unsat,a>0,b>0,(a-b)*r>=0,r*(a-b)<0)
test('collisionless',z.unsat,p>2,r==2,q==p*r,q<0.3)
test('chemical',z.sat,a>0,b>0,a<1,b>1,a+b==2,p==1,q==1,a*a<1,b*b>1)
test('coherent',z.unsat,x*x+y*y<=1,p==x*x+y*y,p>1)
test('stress_reversal',z.sat,x>0,a>0,b<0,x==a+b,q==a+2*b,q<0)
for prec in (192,320):
 ctx.prec=prec
 def out(tag,*v):print(prec,tag,*(i.str(12) for i in v))
 M=A('2.435e18');mp=A('.938272');f=(M*mp).sqrt();G=A(1500);m=A('10.7819495619')
 v=A('1180484.28888');sig=A('6.01004481e12');pi=A.pi()
 L=A('1.88772118613e-9')/(2*M**2);l=L*v;eps=f/(A(6).sqrt()*M)
 D=A('.005')
 h=(pi*pi*A('10.75')/90).sqrt()
 # g=10.75. Central and worst geometry
 T=lambda gap,C: (gap*M/(C*sig*h)).sqrt()*1000
 out('f,eps,mI_over_v,plateau_mH',f,eps,m/v,(12*eps).sqrt()*M/f)
 out('frozen_angular_scale',l,G**4*l*l)
 for mu in (A(1),m,G):
  kap=m**4*l*((m**2/mu**2).log()-1)/(32*pi*pi)
  ang=abs(kap).sqrt()/v
  H=ang*A(8)/(pi*(m/ang).log())
  out('CW_mu_lift_mass_wallString_H',mu,kap,ang,H)
 for rho in (A('.0755'),A('.0755','.0005')):
  chi=rho**4
  mass=(2*chi).sqrt()/f
  gap=2*chi*(1-D.cos())
  out('m_meV,m_mp,gap,T,Tworst',mass*10**12,mass/mp,gap,T(gap,A('1.6')),T(gap,A(10)))
  assert T(gap,A('1.6'))>10 and T(gap,A(10))<10
  for n in [1,5,6,11,12,13,14]:
   d=n*v/f;P=2*chi*(1-d.cos())
   out('n_T_Tworst_ratio',A(n),T(P,A('1.6')),T(P,A(10)),2*P/(mass*n*v)**2)
  for R in (A('.5'),A(1),A(2)):
   # Hold a+b fixed. a=visible, R=b/a.
   gapU=2*chi*(1-(1-2*R/(1+R)**2*(1-(2*D).cos())).sqrt())
   out('ratio_gapU_T',R,gapU,T(gapU,A('1.6')))
  # Normalized two-flavor leading chiral energy per sector
  zeta=A('.48');u=4*zeta/(1+zeta)**2
  gapC=8*chi/u*(1-(1-u*(D/2).sin()**2).sqrt())
  out('chiral_ratio',gapC/gap)
  # diagnostic relative to pivot derivative and curvature at zero
  w=(G/(4*pi*v))**2
  sl=chi*D/(2*l*G**4)
  cu=chi*D**2/v**2/(G**4*A('.0174897780892')/M**2)
  out('D1_slope_curvature_D7_shell_bounds',sl,cu,105*w**3*sl,91*10395*w**6*cu)
  # elementary upper bound |angular potential derivative| <= chi
  # for curvature use |sin(D(x))-sin(D(0))| <= D |x|^7 and odd moment cancellation
  out('D7_slope_for_14',105*w**3*sl*14*v/(f*D))
  for coeff in (A('.1'),A(8)/27,A(1),A(10)):
   p=A(8)/27;r=f*(p/coeff)**(A(1)/8)
   mr=((8-p)*coeff*r**6/M**4).sqrt()
   out('lambda_r_m_meV_mr_eV_alpha_rad_loopRatio',coeff,r,mass*f/r*10**12,mr*10**9,2*(2*M/(27*r))**2,6*r**4/(16*pi*pi*p*mp**4))
 g=A('106.75');R=A('10.75')/g
 C=A(43)/7*R**(A(1)/3)
 out('thermal_coefficient_free_Bmax',A(4)/7*R**(A(4)/3),C,2*C,A('.3')/(C+A('.3')))
 out('BBNmaximum',A('.3')/(A(43)/7+A('.3')))
 out('widths',m**3/(32*pi*v**2),m**3/(64*pi*v**2))
 out('Gmu_1MeV',v*v/(8*M*M)*(m*M/(h*A('1e-6'))).log())
# numerical posterior, log likelihood relative to Delta=0
C=43/7*(10.75/106.75)**(1/3)
like=lambda t:exp(-.5*((.154+t)/.11)**2)
for prior in ('flat_Delta','flat_B'):
 density=lambda t:like(t)*(1 if prior=='flat_Delta' else C/(C+t)**2)
 def cdf(t):return quad(density,0,t,epsabs=1e-13)[0]/quad(density,0,4,epsabs=1e-13)[0]
 print('conditional',prior,*['%.10g'%brentq(lambda t:cdf(t)-p,0,4) for p in (.5,.95)],'tail .062823','%.9g'%(1-cdf(.062823)))
for t in [0,.027,.062823,.3,2*C]:
 print('delta logLratio %.10g %.10g'%(t,-.5*t*(t+.308)/.11**2))
def read(tag):return np.loadtxt(tag+'.log',skiprows=1)
u=read('exchange');p=read('plasma');d=read('dispersion');w=read('modes')
assert np.ptp(u[u[:,1]==1,8])<.001 and u[:6,8].min()>.027 and u[:6,8].max()<.3
assert p[p[:,0]>=0,10].max()<.01 and p[p[:,0]<0,10].max()>1
assert d[:4,5].min()>.1 and d[-1,5]<.1
for mode,g in ((0,100),(-1,10),(-1,100)):
 sel=w[(w[:,0]==mode)&(w[:,1]==g)&(w[:,2]==50)]
 print('linear stress',mode,g,'failures',sum(sel[:,9]>0),'of',len(sel)-1)
