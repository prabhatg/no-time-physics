"""Agent B independent checks of LAW-0408 (#868)."""
import math
# 1. Seesaw arithmetic: m_nu = m_D^2 / M_N with M_N = M_I (f = 1), atmospheric scale sqrt(2.509e-3) eV
m_atm = math.sqrt(2.509e-3)*1e-9   # GeV
for tag, MI in [("3221 common-kappa", 1.392777e8), ("3221 reference thresholds", 1.476501e10), ("421 common-kappa", 1.220063e11)]:
    mD = math.sqrt(m_atm*MI); mnu_top = 100**2/MI
    print(f"{tag:28s} M_I {MI:.3e} GeV: m_D needed {mD*1e3:.1f} MeV; a 100 GeV Dirac mass gives {mnu_top*1e9:.3e} eV ({mnu_top/m_atm:.2e} x too large); suppression 100 GeV/m_D = {100/mD:.0f}")
# 2. Lifetime scaling tau ~ M_U^4 / alpha_U^2 between the two chains
r = (5.924317e16/2.042506e14)**4 * (0.02284563/0.0214534)**2
print(f"tau ratio from M_U^4/alpha^2: {r:.3e}; A's lifetimes ratio: {5.68e38/7.05e28:.3e}")
# 3. Hyper-K expected events for tau = 5.68e38 yr: 190 kt fiducial x 10 yr, 3.34e32 protons per kt, efficiency ~0.4 (rough)
print(f"Hyper-K events in 10 yr (rough, eff 0.4): {190*10*3.34e32*0.4/5.68e38:.1e}  (A: 4.2e-4)")
