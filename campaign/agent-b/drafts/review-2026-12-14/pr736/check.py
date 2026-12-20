from fractions import Fraction as Fr
print("== 1. A's 4/3 bound is the van Dam-Veltman-Zakharov factor")
print(" exchange amplitude ~ T1.T2 - c T1 T2 (traces); massless spin-2 c = 1/2, massive spin-2 c = 1/3")
M=Fr(1)  # slow matter: T00 = M, trace T = -M (mostly-plus)
for name,c in [("massless",Fr(1,2)),("massive",Fr(1,3))]:
    mm=M*M-c*(-M)*(-M); ml=M*M   # light is traceless: only T1.T2 survives (normalised to same T1.T2)
    print(" %-8s: matter-matter %s, matter-light %s, ratio matter/light %s"%(name,mm,ml,mm/ml))
print(" at equal light coupling a massive mode pulls slow matter (2/3)/(1/2) = %s times harder"%(Fr(2,3)/Fr(1,2)))
print("== 2. Where it bites: Yukawa range of the massive continuum vs Cassini |gamma-1| < 2.3e-5 at ~1 AU")
import math
for lk in [1e-25,5e-19]:
    for s in [0.08550169,6.0]:
        rng=lk/math.sqrt(s)
        print(" l_k=%.0e m, s=%.3g: range %.2e m, Yukawa factor at 1 AU = exp(-%.1e)"%(lk,s,rng,1.496e11/rng))
print(" any continuum with range far below laboratory scales is invisible to Cassini and torsion balances (52 um)")
print("== 3. Parameter count in the two-pole fit: 2 masses + 2 weights + contact c = 5 unknowns; A fixed one ratio to 1.1")
print(" so 4 readings leave zero degrees of freedom: the two-pole 'fit' is a solve, not a test (A says so)")
