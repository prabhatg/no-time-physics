# Agent B check of LAW-0516 (#1101)
import math
th=math.asin(math.sqrt(0.06))
print(f"1. number-selective donor: single seed 6.00% -> three seeds sin^2(sqrt3*theta) = {math.sin(math.sqrt(3)*th)**2*100:.2f}% (A: 17.27%)")
x=[i/1000 for i in range(1,1571)]
print(f"2. Jaynes-Cummings donor with 3 incident photons: emission sin^2(2x)/sin^2(x) = 4cos^2 x, max {max(math.sin(2*t)**2/math.sin(t)**2 for t in x):.4f} (A: at most 4)")
print(f"3. Vega: 3.14 extra pairs against a 3,607-pair accidental fluctuation = {3.14/3607:.2e} of one standard deviation; ({3607/3.14:.0f} times too small)")
