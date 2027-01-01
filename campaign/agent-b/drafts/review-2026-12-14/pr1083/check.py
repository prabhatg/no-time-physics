# Agent B check of LAW-0508 (#1083)
import math
L=0.535834e-2
print(f"1. loss {L*100:.4f}% -> apparent lifetime 877.8/(1-L) = {877.8/(1-L):.3f} s; share of the 1.160% gap = {L/0.0116*100:.1f}%")
print(f"   against the proton beam 888.1 +- 2.0: {(888.1-877.8/(1-L))/2.0:.2f} SE short")
print(f"2. Rb coincidences 45099/48702 = {45099/48702*100:.2f}% measured, rule allows at most 0.2872%")
print(f"3. aCORN predicted -0.09872 vs -0.10782 +- 0.00182: {(-0.09872+0.10782)/0.00182:.2f} SE")
