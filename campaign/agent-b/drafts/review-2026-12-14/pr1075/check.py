# Agent B check of LAW-0506 (#1075)
import math
L=1.22089e19
floor=1e-12*L
print(f"1. Propagator bound 20000*exp(-1e-12 r): mass floor 1e-12 x {L:.5e} GeV = {floor:.4e} GeV")
print(f"   against the electron mass 0.000511 GeV: {floor/0.000510999:.2e} times too heavy")
r=math.log(20000)/1e-12
print(f"   the bound only beats the trivial value 1 beyond r = {r:.3e} lattice steps")
