"""Specified thermal histories only. Arb constants and inverse-decay optical depth."""
from contact import *
zeta=A(3).zeta()
target=A('.120')
for g in map(A,['106.75','228.75','405']):
    T=(30*F**2/(pi**2*g)).root(4)
    yield0=135*zeta/(4*pi**4*g)
    omega=A('2.742e8')*H*yield0
    report('gs TRmax Yeq omega_eq m_eV_for_target dilution',g,T,yield0,omega,H*10**9*target/omega,omega/target)
    assert omega>target
def depth(mass,w,g):
    # Single Majorana gaugino, two spin states, one massless gauge channel.
    width=mass**5/(48*pi*M*M*w*w)
    rat=width/(pi*(g/90).sqrt()*mass**2/M)
    K=(-2*A('.5').cosh()).exp()/2
    D=2/(3*zeta)*K*A(2).log()*rat
    return width,rat,D
for m in map(A,[280000,410000]):
    for w in [H,A('.0022747'),A(3000)]:
        gamma,rat,D=depth(m,w,A(405))
        report('m w gamma ratio depth_floor',m,w,gamma,rat,D)
        if w==H:assert D>1000
    TR=(30*F**2/(pi**2*405)).root(4)
    report('min_prompt_fraction', (m/TR)**4)
# In a late bath with x0>=50 and no other channels. K1(x) <= exp(-x)*sqrt(pi/2x)*exp(1/2x)
# via cosh(t)>=1+t^2/2 in the integral. ∫x^3 K1 ≤ const ∫x^3 exp(-x)
for m in map(A,[280000,410000]):
    width,rat,D=depth(m,H,A('106.75'))
    x=A(50)
    hi=2/(3*zeta)*rat*(pi/(2*x)).sqrt()*(1/(2*x)-x).exp()*(x**3+3*x*x+6*x+6)
    report('late_bath T0_max optical_depth_ceiling',m/50,hi)
report('nonthermal_if_one_per_L',H*A('.13315')/1100)
