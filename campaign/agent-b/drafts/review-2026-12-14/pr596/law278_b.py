# Agent B checks of LAW-0278 (#596): null-branching estimator = signed Born series (sign problem)
import numpy as np
from scipy.integrate import quad
from scipy.special import j1
m=1.0
for T in [1,3,6,10]:
    mu=(1-np.cos(m*T))/m**2
    absw=(np.cosh(m*T)-1)/m**2
    A=quad(lambda s: np.sinh(m*(T-s))*abs(np.cos(m*s))/m,0,T,limit=400)[0]
    print(f"T={T}: mean {mu:.6f} abs-weight {absw:.4f} A {A:.4f} minC {100*(A/mu)**2:.6g}  abs-precision cost 100*A^2/T^4 {100*A**2/T**4:.4g}")
# spatial integral of 4D retarded KG Green function: null term t plus interior -m J1 part -> sin(mt)/m
for t in [0.5,2.0,5.0]:
    inner=quad(lambda r: 4*np.pi*r**2*(-m*j1(m*np.sqrt(t*t-r*r))/(4*np.pi*np.sqrt(t*t-r*r))),0,t,limit=400)[0]
    print(f"t={t}: null t + interior {t+inner:.8f} vs sin(mt)/m {np.sin(m*t)/m:.8f}")
print("mu near zero at mT=2*pi*k: 1-cos(6) =",1-np.cos(6.0),"so the mT=6 row is ill-conditioned, not extra exponential growth")
