# Agent B: sudden-release relic vs inflation scale; analytic rho_c/s ~ 3 u^2 T_rh
import numpy as np, release_b as R
from scipy.optimize import brentq
def relic_at(u):
    R.u=u; R.A=3*R.M**2*R.m**2*u*u; return R.run(0.01, x0=0.2, xend=60)
for u in [0.106697,0.01,1e-3,1e-4,1e-5]:
    r,_,T=relic_at(u)
    Trh=(30*3*R.M**2*R.m**2*u*u/(106.75*np.pi**2))**0.25
    print('u=%.3e  relic/target=%.4e  analytic 3u^2T_rh/target=%.4e  T_rh=%.4g GeV  A^(1/4)=%.4g GeV'%(u,r,3*u*u*Trh/R.target,Trh,R.A**0.25))
uu=brentq(lambda lu: np.log(relic_at(10**lu)[0]),-7,-3)
print('target met at u=%.3e, H_inf=%.3e GeV, T_rh=%.3g GeV (g*=106.75 assumed)'%(10**uu,10**uu*R.m,(30*R.A/(106.75*np.pi**2))**0.25))
