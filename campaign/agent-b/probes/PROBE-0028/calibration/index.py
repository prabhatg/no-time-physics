"""PROBE-0028 · refractive index and dispersion of the media at rest.  Calibration inputs, independent of any drag reading.
Standard library only.  Wavelengths are vacuum wavelengths in micrometres.

water(lam, t_c)          IAPWS R9-97 (Harvey, Gallagher, Levelt Sengers 1998), index with respect to vacuum, with the
                         density of air-free water at one atmosphere from Tanaka et al. 2001 (CIPM).
fused_silica(lam)        Malitson 1965, 20 C.  The abstract does not say whether the index is relative to air; the primary
                         reading takes it as relative to air and multiplies by air(lam); the other reading is a sensitivity.
air(lam, t_c)            Edlen 1966 for standard air at 15 C and 760 torr, scaled to t_c by density.
cauchy(points)           n = A + B/lam^2 + C/lam^4 through index values stated for a glass or crystal melt.
Each returns a function n(lam).  dispersion(n, lam) = lam dn/dlam by a central difference; group(n, lam) = n - lam dn/dlam."""
import math

A = (0.244257733, 9.74634476e-3, -3.73234996e-3, 2.68678472e-4, 1.58920570e-3, 2.45934259e-3, 0.900704920, -1.66626219e-2)
L_UV, L_IR, T_STAR, RHO_STAR, LAM_STAR = 0.2292020, 5.432937, 273.15, 1000.0, 0.589
SIGMA = dict(water=1.5e-5, fused_silica=1.05e-5, air=3e-6)       # stated absolute uncertainties of the index


def water_density(t_c):
    """kg/m^3, air-free water at 101325 Pa, 0 to 40 C (Tanaka, Girard, Davis, Peuto, Bignell 2001)."""
    return 999.974950 * (1.0 - (t_c - 3.983035) ** 2 * (t_c + 301.797) / (522528.9 * (t_c + 69.34881)))


def water(t_c):
    def n(lam):
        r, T, l = water_density(t_c) / RHO_STAR, (t_c + 273.15) / T_STAR, lam / LAM_STAR
        q = r * (A[0] + A[1] * r + A[2] * T + A[3] * l * l * T + A[4] / (l * l) + A[5] / (l * l - L_UV ** 2) + A[6] / (l * l - L_IR ** 2) + A[7] * r * r)
        return math.sqrt((1.0 + 2.0 * q) / (1.0 - q))
    return n


def air(t_c=20.0):
    def n(lam):
        s2 = 1.0 / (lam * lam)
        return 1.0 + 1e-8 * (8342.13 + 2406030.0 / (130.0 - s2) + 15997.0 / (38.9 - s2)) * 288.15 / (t_c + 273.15)
    return n


def fused_silica(relative_to_air=True, t_air=20.0):
    def n(lam):
        l2 = lam * lam
        v = math.sqrt(1.0 + 0.6961663 * l2 / (l2 - 0.0684043 ** 2) + 0.4079426 * l2 / (l2 - 0.1162414 ** 2) + 0.8974794 * l2 / (l2 - 9.896161 ** 2))
        return v * air(t_air)(lam) if relative_to_air else v
    return n


def cauchy(points):
    """points: [[lam_um, n], ...], two or more.  Least squares for n = A + B/lam^2 (two points) or + C/lam^4 (three or more)."""
    k = 2 if len(points) == 2 else 3
    rows = [[1.0, p[0] ** -2, p[0] ** -4][:k] for p in points]; y = [p[1] for p in points]
    M = [[sum(r[i] * r[j] for r in rows) for j in range(k)] for i in range(k)]; b = [sum(r[i] * v for r, v in zip(rows, y)) for i in range(k)]
    for i in range(k):                                   # Gauss-Jordan with partial pivoting
        p = max(range(i, k), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]; b[i], b[p] = b[p], b[i]
        d = M[i][i]; M[i] = [x / d for x in M[i]]; b[i] /= d
        for r in range(k):
            if r != i:
                f = M[r][i]; M[r] = [x - f * z for x, z in zip(M[r], M[i])]; b[r] -= f * b[i]
    c = b + [0.0] * (3 - k)
    return lambda lam: c[0] + c[1] * lam ** -2 + c[2] * lam ** -4


def dispersion(n, lam, h=1e-4):
    return lam * (n(lam * (1 + h)) - n(lam * (1 - h))) / (2 * h * lam)


def group(n, lam):
    return n(lam) - dispersion(n, lam)


def medium(spec):
    """spec from a reading: {"source": "water", "t_c": 18} | {"source": "fused_silica"} | {"source": "stated", "points": [[lam, n], ...]} |
    {"source": "air", "t_c": 20} | {"source": "vacuum"}.  Returns (function, absolute uncertainty of n)."""
    s = spec["source"]
    if s == "water": return water(spec.get("t_c", 18.0)), SIGMA["water"]
    if s == "fused_silica": return fused_silica(spec.get("relative_to_air", True)), SIGMA["fused_silica"]
    if s == "air": return air(spec.get("t_c", 20.0)), SIGMA["air"]
    if s == "vacuum": return (lambda lam: 1.0), 0.0
    if s == "stated": return cauchy(spec["points"]), spec.get("sigma_n", 1e-4)
    raise ValueError(s)


if __name__ == "__main__":
    for name, n, lam in (("water 20 C", water(20.0), 0.5893), ("water 15 C", water(15.0), 0.5893), ("water 20 C", water(20.0), 0.4500), ("water 20 C", water(20.0), 0.6870),
                         ("fused silica, as printed", fused_silica(False), 0.6328), ("fused silica, times air", fused_silica(True), 0.6328), ("air 20 C", air(20.0), 0.6328), ("air 15 C", air(15.0), 0.5893)):
        print("%-26s lam %.4f  n %.6f  lam dn/dlam %+.5f  n_g %.5f  n n_g - 1 %.5f" % (name, lam, n(lam), dispersion(n, lam), group(n, lam), n(lam) * group(n, lam) - 1))
    print("water density 20 C %.4f, 4 C %.4f" % (water_density(20.0), water_density(4.0)))
    f = cauchy([[0.4861, 1.6321], [0.5893, 1.6200], [0.6563, 1.6150]]); print("cauchy through three made-up flint points: n(0.5893) %.5f, lam dn/dlam %+.5f" % (f(0.5893), dispersion(f, 0.5893)))
