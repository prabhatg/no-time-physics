# Agent B independent checks of LAW-0277 (#594)
import numpy as np
from scipy.special import betainc
from scipy.integrate import quad
rng=np.random.default_rng(277)
R=1/3400; b=3/52
# 1. Independent Monte Carlo of U+E: weight S(t)L^-1/2 F(u) dt dL, sample u ~ F(u)du and t ~ S(t)/t
F=lambda u: betainc(1/3,1/3,min(-np.expm1(-2*u),np.exp(-2*u)))**3
grid=np.linspace(1e-6,25,200001); fw=np.array([F(x) for x in grid[::50]]); g=grid[::50]
cdf=np.cumsum(fw); cdf/=cdf[-1]
def sample_u(n): return np.interp(rng.random(n),cdf,g)
for tau in [1.0,1.5,1.75]:
    n=2_000_000
    u=sample_u(n); t=rng.gamma(2,tau,n)   # S(t)/t with S~t^2 e^{-t/tau} -> Gamma(2,tau)
    L=(u/(b*t))**2; O=L/(1+R+L)
    print('tau',tau,'quantiles .16 .5 .84', np.round(np.quantile(O,[.16,.5,.84]),4),'P(.65-.75)',round(np.mean((O>.65)&(O<.75)),4))
# 2. dilation law: t->r t gives L->L/r^2
u=sample_u(500000); t=rng.gamma(2,1.5,500000)
L1=(u/(b*t))**2; L2=(u/(b*2*t))**2
print('median ratio for r=2:',round(np.median(L1)/np.median(L2),4))
# 3. observed Omega_L=0.69 percentile under central case
u=sample_u(2_000_000); t=rng.gamma(2,1.5,2_000_000); L=(u/(b*t))**2; O=L/(1+R+L)
print('percentile of Omega_L=.69:',round(np.mean(O<.69),4))
# 4. quartic oscillator equation of state: V ~ phi^n gives <w>=(n-2)/(n+2) (Turner 1983)
for nn in [2,4,6]:
    # virial: <p>=<K-V>, <rho>=<K+V>; <K>=(n/2)<V>
    print('n',nn,'w=',(nn-2)/(nn+2))
# numerical check for n=4 oscillation
def wavg(nn):
    # energy E=1: phidot=sqrt(2(1-phi^n)); time-average over quarter period
    num=quad(lambda p:(1-phi_n(p,nn)-phi_n(p,nn))/np.sqrt(2*(1-phi_n(p,nn))),0,1,limit=200)[0]
    den=quad(lambda p:1/np.sqrt(2*(1-phi_n(p,nn))),0,1,limit=200)[0]
    return num/den
phi_n=lambda p,nn: p**nn
print('numeric <w> for phi^4:',round(wavg(4),6))
