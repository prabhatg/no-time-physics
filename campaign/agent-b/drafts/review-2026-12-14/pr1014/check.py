# B: LAW-0478's mediator against the standard QCD axion (Grilli di Cortona et al. 1511.02867)
from math import sqrt, pi
hc=1.973269804e-7          # eV m
mN=939.565e6; mp=938.272e6; M=2.435e27; P=134.98e6; F=92.1e6; gA=1.2754
f=sqrt(M*mp)               # A's inherited scale, eV
b=F/(2*f); u=2*b*b/(1+2*b*b+sqrt(1+4*b**4)); mix=b/sqrt((1-u)**2+b*b)
mA=P*sqrt(u); gA_=gA*mN/F*mix; aA=gA_**2/(4*pi)
print(f"A: f {f/1e9:.4g} GeV  mass {mA*1e3:.4f} meV  range {hc/mA*1e6:.3f} um  g {gA_:.4g}  alpha*lambda^2 {aA*(hc/mA)**2:.4g} m^2")
# leading-order small-b forms
print("A small-b: mass/(m_pi F/f) =", mA/(P*F/f), " g/(gA mN/f) =", gA_/(gA*mN/f))
# QCD axion at the same f_a
ma=5.691e-6*(1e21/f)       # eV, 5.691 ueV at f_a = 1e12 GeV = 1e21 eV
for Cp in (0.47,):
    g=Cp*mN/f; a=g*g/(4*pi)
    print(f"QCD axion at same f: mass {ma*1e3:.4f} meV  range {hc/ma*1e6:.2f} um  g_p {g:.4g}  alpha*lambda^2 {a*(hc/ma)**2:.4g} m^2")
    print(f"ratios A/QCD: mass {mA/ma:.3f}  g {gA_/g:.3f}  alpha*lambda^2 {aA*(hc/mA)**2/(a*(hc/ma)**2):.3f}")
