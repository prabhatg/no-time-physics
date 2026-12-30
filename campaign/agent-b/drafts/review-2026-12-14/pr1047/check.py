# Agent B check of LAW-0495 (#1046) and LAW-0496 (#1047)
import numpy as np
hbar=1.054571817e-34; me=9.1093837015e-31; c=2.99792458e8; alpha=7.2973525693e-3
tauC=hbar/(me*c*c); print("LAW-0495: (2 alpha/3) x reduced Compton time =",(2*alpha/3)*tauC,"s (Abraham-Lorentz tau_0 = 6.27e-24 s)")
print("LAW-0495: Xu row at 3.0107 s, (0.36367-0.28254)/0.00878 =",round((0.36367-0.28254)/0.00878,2),"quoted errors above the joint limit")
# LAW-0496: doublet momentum profile on the shared reference: -q on [0,t), +q on [t,2t)
def R(tau,t=1.0,q=1.0,N=200000):
    s=np.linspace(-1,4,N); ds=s[1]-s[0]
    f=lambda x: np.where((x>=0)&(x<t),-q,np.where((x>=t)&(x<2*t),q,0.0))
    return np.sum(f(s)*f(s-tau))*ds
r0=R(0)
for tau in (0,1/3,2/3,1.0): print(f"LAW-0496 cross term at delay {tau:.3f} t: {R(tau)/r0:+.4f} of the undelayed value")
# single loop phase on a free pair with reduced mass mu: momenta p0+q then p0-q for t each
mu=1.0; q=0.3; t=2.0; p0=0.7
dphase=(((p0+q)**2+(p0-q)**2-2*p0**2)*t/(2*mu))
print("LAW-0496 kinetic phase excess q^2 t/mu:",dphase,"=",q*q*t/mu)
# fourth difference of a quartic dispersion is independent of the starting momentum
for p in (0.0,0.5,2.0):
    E=lambda x: x**4
    d4=E(p+4*q)-4*E(p+3*q)+6*E(p+2*q)-4*E(p+q)+E(p)
    print(f"  fourth difference of p^4 at p0={p}: {d4:.6f} (24 q^4 = {24*q**4:.6f})")
