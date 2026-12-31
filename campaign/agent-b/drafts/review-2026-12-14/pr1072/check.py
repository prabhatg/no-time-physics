# Agent B check of LAW-0505 (#1072)
import math
a=1/137.035999
print(f"1. alpha^-1 = 4 pi N K with K = 3.50157258: per field {4*math.pi*3.50157258:.4f}, N for 137.036 = {137.035999/(4*math.pi*3.50157258):.4f}")
d=a/(3*math.pi)*math.log(6.07/1.81)
print(f"2. massless unit-charge Dirac copy, running between 1.81 and 6.07 GeV^2: {d:.6f}; 4 copies {4*d:.6f}, 8 copies {8*d:.6f}")
print(f"   8 copies vs OPAL .00440 +- .000782: {(8*d-0.00440)/0.000782:.2f} standard errors")
c=(a/math.pi)**2*(119/36-math.pi**2/3)
print(f"3. electron g-2 from one extra equal-mass lepton loop: {c:.3e}; three extra copies {3*c:.3e} at order alpha^2")
print(f"   against the a_e measurement uncertainty of about 1.3e-13: {3*c/1.3e-13:.1e} times")
