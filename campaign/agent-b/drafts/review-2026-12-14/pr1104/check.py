# Agent B check of LAW-0517 (#1104)
import math
from statistics import NormalDist
hbar=6.582119569e-16  # eV s
E=2.31239e-3
print(f"1. update interval hbar/E* = {hbar/E*1e12:.4f} ps (A: 0.285 ps); E* = 2.312 meV is the usual dark-energy scale")
# Planck-like rho_Lambda for comparison
G=6.67430e-11; c=299792458.0; hbarJ=1.054571817e-34; eV=1.602176634e-19
for h,OL in ((0.6766,0.6889),):
    H0=h*100e3/3.0856775814913673e22
    rho=3*H0**2/(8*math.pi*G)*OL*c**2      # J/m^3
    Es=(rho*(hbarJ*c)**3)**0.25/eV
    print(f"   Planck 2018 (h {h}, Omega_L {OL}): rho_L^(1/4) = {Es*1e3:.3f} meV")
print(f"2. DESI: chi2 9.59 against 20.02 for Lambda: delta {20.02-9.59:.2f} with no DESI-fitted parameter; Unite costs +14.52; net {14.52-(20.02-9.59):+.2f} against the curve")
p=3.0e-5
print(f"3. Unite tail probability {p:g}: {NormalDist().inv_cdf(1-p/2):.2f} sigma two-sided, {NormalDist().inv_cdf(1-p):.2f} one-sided")
print("4. A's class restriction (single-density fluid crossing w = -1 has negative sound speed squared) is the phantom-divide no-go of Vikman (astro-ph/0407107); the escape through a second internal degree of freedom is Hu's two-field construction (astro-ph/0410680). A cites neither.")
