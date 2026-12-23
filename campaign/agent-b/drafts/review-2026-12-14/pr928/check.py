"""Agent B replay of LAW-0437 (#928). Own code: Diosi-Penrose heating per unit mass with a Gaussian smearing length R."""
from math import pi, sqrt
hbar=1.054571817e-34; G=6.67430e-11
coef=1.00114887                     # A's record-rule coefficient on Gamma = coef * E_G / hbar
P=lambda R: coef*hbar*G/(4*sqrt(pi)*R**3)   # W/kg, standard DP bulk heating rate for a Gaussian mass density of width R
R_A=2.19908523301e-12               # A's Gaussian-equivalent length (wave numbers up to 5e11 per metre)
p=P(R_A)
print("== 1. heating at A's R = %.4e m: %.2f pW/kg (A: 93.46); with 90%% recovery and 99.9%% nuclear mass: %.2f pW/kg (A: 84.03)"%(R_A,p*1e12,p*0.9*0.999*1e12))
for target in (15e-12,10e-12):
    print("   smearing length needed to bring heating down to %.0f pW/kg: R >= %.2e m"%(target*1e12,R_A*(p/target)**(1/3)))
R_Ge=0.54e-10                        # Donadi et al., Nature Physics 17, 74 (2021): parameter-free DP excluded for R0 below about 0.54 Angstrom
print("== 2. at the germanium limit R = 0.54 Angstrom the heating is %.2e pW/kg, far below A's 45 pW/kg threshold"%(P(R_Ge)*1e12))
print("   so the frozen copper test can only catch the unsmoothed rule, which the germanium data already exclude unless the noise is cut off below gamma-ray frequencies")
