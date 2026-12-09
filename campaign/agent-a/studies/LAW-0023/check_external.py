"""Independent calibration-only range check for LAW-0023. No target measurements are read."""
from itertools import product
from math import cos, radians, sin, pi, atan2
import json
from pathlib import Path
import numpy as np

x, y = 3.97, 4.59
sx, sy = np.hypot(0.46, 0.29), np.hypot(1.20, 0.85)
R, Rlow, Rhigh = [0.66, 0.85, 0.78, 0.25], [0.21, 0.21, 0.12, 0.25], [0.18, 0.14, 0.12, 0.16]
d, dlow, dhigh = [117, 145, 160, 288], [9, 14, 20, 29], [14, 23, 19, 15]
def bounds(i, size):
    a, b = radians(d[i]-size*dlow[i]), radians(d[i]+size*dhigh[i])
    vals = []
    for xx, yy in product([x-size*sx,x+size*sx], [y-size*sy,y+size*sy]):
        phi = atan2(-xx, yy)
        extrema = [a, b] + [phi+k*pi for k in range(-4,6) if a <= phi+k*pi <= b]
        for t, rr in product(extrema,[max(0,R[i]-size*Rlow[i]), min(1,R[i]+size*Rhigh[i])]):
            vals.append(rr*(yy*cos(t)-xx*sin(t)))
    return [min(vals),max(vals)]
rows = []
for i in range(4):
    central = R[i] * (y*cos(radians(d[i])) - x*sin(radians(d[i])))
    rows.append(dict(bin=i+1, central_per_mille=central,
                     two_error_variation_per_mille=bounds(i,2),
                     three_error_variation_per_mille=bounds(i,3)))
print(json.dumps(dict(units="per mille", independent_external_calculation=rows,
                      note="Rectangular sensitivity scans, no calibrated joint coverage; shared x,y mean not all per-bin extremes can be reached together."),indent=2))
