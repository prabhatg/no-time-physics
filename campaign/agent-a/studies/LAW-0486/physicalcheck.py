"""Independent binary Ramsey calculation, four-phase quadrature and selection witness."""
from itertools import product
from math import pi, cos, fsum
from fractions import Fraction as F


def parity(scan, repeat=False, washed=True):
    # Relative kicks ±pi/3 match the first moment. Four common phases
    # integrate this second-degree trigonometric product exactly.
    common = range(4 if washed else 1)
    means = []
    for step, prep, read in product(common, (-1, 1), (-1, 1)):
        theta = step*pi/2
        if repeat:
            read = prep
        phase_b = theta + scan + (read - prep)*pi/3
        # Explicit transition labels, including no-transition outcomes.
        means.append(fsum(a*b * (1+a*cos(theta))*(1+b*cos(phase_b))/4
                          for a,b in product((-1, 1), repeat=2)))
    return fsum(means)/len(means)


for repeat, washed, target in [(False, True, 1/8), (True, True, 1/2),
                                (False, False, 1/4)]:
    print(f'same={repeat} washed={washed} parity(0)={parity(0,repeat,washed):.6f}')
    for j in range(16):
        x = j*pi/8
        assert abs(parity(x,repeat,washed) - target*cos(x)) < 1e-12

# Selection witness. The retention factor for either parity is a
# linear-fractional function of signed cosine. Check endpoints exactly.
raw, selected = F(1,8), F(2,5)
limit = (1+raw)/(1+selected)
for retained in (24,71,50,42,66,63,44,43):
    r = F(retained,100)
    for c in (-1, 1):
        keep = [r*(1+s*selected*c)/(1+s*raw*c) for s in (-1,1)]
        assert all(0 <= v <= 1 for v in keep)
        p = [(1+s*raw*c)/2 for s in (-1,1)]
        assert p[0]*keep[0]+p[1]*keep[1] == r
        assert (p[1]*keep[1]-p[0]*keep[0])/r == selected*c
    print(f'retention={retained}% feasible')
print('largest feasible retention for this example',limit)
