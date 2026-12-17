import os,sys
import numpy as np
from scipy.special import kv, roots_legendre
from scipy.integrate import simpson
import z3 as z
from flint import ctx, arb as A
def test(tag,want,*constraints):
 s=z.Solver();s.add(*constraints);assert s.check()==want; print(tag,want)
 if want==z.sat:print(s.model())
x,y,a,b,c,r=z.Reals('x y a b c r')
test('cooling_does_not_use_pole',z.sat,a>0,a*a==14,b*b==2*a*a,b>5,a<5)
test('dephase',z.unsat,a>0,b==2*a,x*a*a==y*b*b,4*y!=x)
test('B_degeneracy',z.sat,b==2*a,a==1,x*a*a==1,y*b*b==r*r,r>0,x==y)
test('pion_and_spin_rounded',z.unsat,88*a-39*b==47,88*b-39*a==2,37*(a-b)==13)
test('pion_and_spin_relaxed',z.sat,88*a-39*b==47,88*b-39*a>=1,88*b-39*a<=3,37*(a-b)==13)
test('trace_flip',z.unsat,c>0,a>3*b,c*x==3*b-a,x>=0)
test('stimulation',z.unsat,x>=0,y>=0,a>=1,y*(1+x)-a*x*y>y)
test('hiding_photon',z.sat,b>=1.88,b<=1.96,a==1.9,a-b==0)
for ctx.prec in [144,224]:
 M=A('2.435e18');p=A('.938272');f=(M*p).sqrt();eps=f/M/A(6).sqrt()
 chi=A('.0755','.0005')**4
 pi=A.pi();zq=A('.48');C=(1-zq)/(1+zq)/3;fp=A('.092')
 def show(tag,*xs): print(ctx.prec,tag,*(q.str(12) for q in xs))
 m=chi.sqrt()/f; L=A('1.973269804e-16')/(A(2).sqrt()*m)
 show('f_GeV_one_meV_lambda_um',f,m*10**12,L*10**6)
 show('SN2025_f_ratio_central_strong',f/10**9,f/A('1.5e9'))
 for e in [A(0),A(8)/3]:
  g=(e-A('1.92','.04'))/(A('137.036')*2*pi*f)
  show("absolute_photon_low_high",abs(g).lower(),abs(g).upper())
  show('photon_coupling_and_CAST_factor',g,A('5.8e-11')/abs(g))
  assert abs(g)<A('1.6e-12')
 for cp,cn in [(A('-.47','.03'),A('-.02','.03')),(A('-.423','.054'),A('.02','.054'))]:
  gp=cp*p/f;gn=cn*A('.939565')/f;gs=p/M/A(6).sqrt()
  sn=abs(gn*gs*L**2).upper()
  show('proton_neutron_scalar_spinMax_minGap',gp,gn,gs,sn,A('8.3e-28')/sn)
  assert sn<A('1.2e-38')
 D=A('.050')*zq/(1+zq)**2;n=A('.16')*A('.19732698')**3
 theta=-eps*p*n/(2*chi-n*D)
 show("dilute_low_high",theta.lower(),theta.upper())
 show('dense_bare_dilute_10pct_pressure',-eps*p*n/(2*chi),theta,A('.7')*theta)
 assert theta < A('-5e-9') and theta>A('-7e-9')
 show('critical_density_fm3',2*chi/D/A('.19732698')**3)
 # central angle at nuclear radius R relative to infinite medium (equal curvature control)
 w=A('6e-15')/L;show('six_fm_upper',(w**2/2).upper())
 coef=A(9)/4/(256*pi**5)*(C/(fp*f))**2*A(5)/3
 for T in [A('.06'),A('.15')]:
  Bose=(1-(-A('.138')/T).exp())**(-3)
  H=(pi**2*A('10.75')/90).sqrt()/M
  gain=coef*1536*Bose/H/(7*pi**2/120)*T**3*(1+(60/A('10.75')).log())/3
  ratio=coef*384*pi**2*Bose/H*T**3
  show('T_Bose_absorptionUpper_NeffGainUpper',T,Bose,ratio,gain)
  assert ratio<A('.03') and gain<A('.02')
os.chdir('../eos');sys.path.insert(0,os.getcwd());from eos import bath
M=2.435e18;f=np.sqrt(M*.938272);C=.52/(3*1.48);fp=.092
pi=np.pi;coef=9/4/(256*pi**5)*(C/(fp*f))**2
def solve(top,mode,n):
 tr,_,E,_=bath(mode)
 t=np.geomspace(.005,top,4*n+1)
 y=(.138/t)[:,None]
 # x=sqrt(s)/T, threshold regularized
 u,w=roots_legendre(n);u=(u+1)/2
 x=2*y+50*u**2;w=w*50*u
 r=(y/x)**2;b=np.sqrt(np.maximum(0,1-4*r))
 base=coef*x**6*b*(1-r)**3*(1.5+b*b/6)*w
 rate=(base*kv(1,x)).sum(axis=1)
 energy=(base*kv(2,x)*x*(1-r)/2).sum(axis=1)
 rho=E(t);tau=tr(rho);H=np.sqrt(rho/3)/M
 gs=(4*rho-tau)*15/(2*pi*pi*t**4)
 jac=t*E(t,1)/(4*rho-tau)
 assert np.min(gs)>10.749 and np.max(gs)<60
 def gain(q):return simpson(q*t**5/H*(10.75/gs)**(4/3)*jac,x=np.log(t))/(7*pi*pi/120)
 return np.array([gs[-1],max(rate*t**5*pi*pi/H),energy[-1]/rate[-1],gain(energy),gain(2.701*rate)])
print('Tmax mode n gS_top maxRateOverH meanEoverT_top DeltaNeff EnergyProxy')
for top in [.06,.15]:
 for mode in [-1,0,1]:
  for n in [64,128]:
   result=solve(top,mode,n)
   print(top,mode,n,*['%.9g'%i for i in result])
   if n==128:assert max(abs(result/previous-1))<.001
   previous=result
test('fixed_spin_pion',z.unsat,a>0,b>0,381*x==a*r,381*y==b*r,x*b!=y*a)
test('independent_current',z.sat,a==1,b==1,381*x==a*r,381*y==b*r+1,x*b!=y*a)
for ctx.prec in [144,224]:
 f=(A('2.435e18')*A('.938272')).sqrt();e=f/A(6).sqrt()/A('2.435e18')
 R=-A('.45')/e;cf=-R/A(6).sqrt()/(3*A('1.27')*A('2.435e18'))
 show('spinRatio_CpiOverF_energyRatio',R,cf,(cf*f/(A(13)/111))**2)
