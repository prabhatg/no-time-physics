import csv
import math
from pathlib import Path

C = 299792.458
ARCSEC = math.pi / 648000
MPC_KM = 3.085677581491367e19
DAYS_PER_MPC_ARCSEC2 = MPC_KM / C / 86400 * ARCSEC**2

def distance_at_70(z):
    # Composite Simpson rule for line-of-sight comoving distance in flat FLRW.
    n = 2048
    h = z / n
    def inverse_expansion(a):
        return (0.3 * (1 + a)**3 + 0.7)**-0.5
    total = inverse_expansion(0) + inverse_expansion(z)
    total += sum((4 if i % 2 else 2) * inverse_expansion(i*h) for i in range(1, n))
    return C / 70 * h * total / 3

def baseline(zl, zs):
    chi_l, chi_s = (distance_at_70(z) for z in (zl, zs))
    return chi_l / (1+zl), chi_l * chi_s / (chi_s - chi_l)

def table(name, rows):
    with Path(name).open("w", newline="") as out:
        w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,".12g") if isinstance(v,float) else v for k,v in row.items()})
