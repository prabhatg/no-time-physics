# Agent B checks of LAW-0279 (#598): induced alpha-G relation, SM content, speed mismatch
import numpy as np
from scipy.special import exp1
g=np.euler_gamma
MPl=1.220890e19; me=0.51099895069e-3
y=np.log(me**2/MPl**2)
print("ln(G me^2) =",round(y,4))
Af=lambda N:N*(np.log(6*np.pi/N)-y-g)/(3*np.pi)
for N in [8,12,13]: print("A's formula, N",N,"1/alpha",round(Af(N),3))
# N needed for 137.036
from scipy.optimize import brentq
print("N for 137.036:",round(brentq(lambda N:Af(N)-137.035999,1,40),3))
# Standard Model charged fermions: sum Nc Q^2 = 3*1 + 3*3*(4/9) + 3*3*(1/9)
print("SM sum Nc Q^2 =",3*1+3*3*4/9+3*3*1/9)
# SM fermion-only estimate with actual masses, cutoff fixed by gravity with all fermion d.o.f.
lep=[.000511,.10566,1.777]; up=[.00216,1.27,172.7]; dn=[.00467,.0934,4.18]
ferm=[(m,1,1) for m in lep]+[(m,3,4/9) for m in up]+[(m,3,1/9) for m in dn]   # (mass,Nc,Q^2)
Ntot=3+18+1.5   # Dirac-equivalent count incl. three Weyl neutrinos
Lam2=6*np.pi*MPl**2/Ntot     # leading 1/G ~ Ntot Lam^2/(6 pi) (sharp proper-time cutoff, x<<1)
inv_e2=sum(Nc*Q2*exp1(m*m/Lam2) for m,Nc,Q2 in ferm)/(12*np.pi**2)
print("SM fermions only: Lambda =%.3e GeV, induced 1/alpha = %.3f (observed 137.036 at q=0)"%(np.sqrt(Lam2),4*np.pi*inv_e2))
# speed mismatch versus GW170817 bound
print("c_EM/c_grav = .8322/.6430 =",round(.8322/.6430,4),"; GW170817: -3e-15 < dc/c < 7e-16, i.e. mismatch excluded by ~14 orders")
