"""Agent B replay of LAW-0449 (#952). Own code and own atomic inputs (rounded)."""
from math import sin, exp, sqrt
hbar=6.582119569e-16; h=4.135667696923859e-15; u=931.49410242e6   # eV s, eV s, eV
me=0.51099895e6
def run(name,mass_u,electrons,B_nuc_per_A,A,nu,ion=0):
    E=mass_u*u-ion*me                       # rest energy of the atom or ion, eV
    B=B_nuc_per_A*A*1e6                     # nuclear binding, eV (electronic binding is ~keV, negligible)
    dE=h*nu
    G=2*B/hbar*sin(dE/(2*E))**2
    print("   %-6s E %.4e eV, B %.4e eV, dE %.4f eV, Gamma %.2f /s, 1/Gamma %.3e s"%(name,E,B,dE,G,1/G))
    return G
print("== 1. Gamma = (2B/hbar) sin^2(dE/2E)")
g1=run("Sr87",86.9088775,38,8.705236,87,429.228004229873e12)
g2=run("Al27+",26.98153841,13,8.331553,27,1121.015393207857e12,ion=1)
print("   A: Sr87 276.62 /s (3.615 ms), Al27 5804.2 /s (A quotes 86 us for the ion pair)")
print("   Sr measured coherence 13 +- 1 s: prediction short by a factor %.0f"%(13*g1))
print("== 2. echo contrasts: independent exchanges keep the Ramsey e^-1; the correlated-history limit")
print("   e^-1 = %.7f; A's limit 0.84233888 = exp(-(sqrt2-1)^2) = %.8f"%(exp(-1),exp(-(sqrt(2)-1)**2)))
print("== 3. elementary neutrinos have B = 0, so the rule predicts no oscillation damping: the neutrino test is null by construction")
