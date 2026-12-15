# Agent B: the LAW-0190 "ratio approaching 24" is the ratio of two one-loop logarithm coefficients.
# Continuum check with complex scalars: the s-wave bubble and the transverse vacuum polarisation both
# grow like log(cutoff); their coefficients are fixed numbers, so their ratio is universal.
import numpy as np
from scipy import integrate
pi=np.pi
# Euclidean 4D, sharp cutoff on the loop momentum, zero external momentum for the bubble
def bubble(Lam,m=1.0):   # int d^4k/(2pi)^4 1/(k^2+m^2)^2
    return integrate.quad(lambda k:2*pi**2*k**3/(2*pi)**4/(k*k+m*m)**2,0,Lam,limit=400)[0]
# scalar QED vacuum polarisation coefficient of p^2 at small p (transverse part), Feynman-parameter form:
# Pi(p^2) = (1/(16 pi^2)) * int_0^1 (1-2x)^2 * log(Lam^2/(m^2+x(1-x)p^2)) dx  -> log coefficient 1/(48 pi^2)
for Lam in [1e2,1e3,1e4]:
    b1,b2=bubble(Lam),bubble(2*Lam)
    print(f"bubble increment per doubling at cutoff {Lam:g}: {b2-b1:.8f}  vs 2 log2/(16 pi^2) = {2*np.log(2)/(16*pi**2):.8f}")
print("vacuum-polarisation log coefficient per complex scalar: 1/(48 pi^2); bubble: 1/(16 pi^2); ratio 3 per channel")
print("LAW-0190 normalisation: bubble increment 2 log2/pi^2, photon increment log2/(12 pi^2); ratio",(2/pi**2)/(1/(12*pi**2)))
print("so 24 = 3 x 8, a ratio of beta-function coefficients set by normalisation and content; the physics is in the finite offset")
