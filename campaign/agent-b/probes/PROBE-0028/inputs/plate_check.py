#!/usr/bin/env python3
"""Stage 1 support, written after the freeze (a16390b7) and before any reading
is transcribed: the first-order reading of a parallel-faced plate in uniform
motion, for any direction of motion and any incidence.

It checks, by exact transformation with an invariant speed C (kappa = (c/C)^2)
and a central difference in the plate's speed, that

  plate moving in its own plane      A = n*n_g - kappa                (frozen class F)
  plate moving along its normal,
    normal incidence                 A = n_ext*n_g - kappa            (frozen class R)
  tilted plate moving along the beam A = n_ext*n_g - kappa*cos(th - th_r)
  tilted plate moving along its
    normal                           A = n_ext*n_g*cos(th) - kappa*cos(th_r)

where the phase change on setting the plate in motion is
  dPhi = -(omega / c^2) * (path in glass) * (speed named in each line) * A,
the speed being the component along the beam inside the glass for the first
line and the plate's own speed for the others, n_g = n + omega dn/domega,
th the angle of incidence in the exterior and th_r the angle of refraction.

No measured value enters. Usage: python3 plate_check.py
"""
import math

C_LIGHT = 299792458.0

def n_silica(lam_um):
    # Malitson 1965 form, used here only as a smooth dispersive index
    l2 = lam_um * lam_um
    return math.sqrt(1 + 0.6961663 * l2 / (l2 - 0.0684043 ** 2)
                     + 0.4079426 * l2 / (l2 - 0.1162414 ** 2)
                     + 0.8974794 * l2 / (l2 - 9.896161 ** 2))

def n_of_omega(om):
    return n_silica(2 * math.pi * C_LIGHT / om * 1e6)

def phase(om, th, n_ext, kappa, vt, vz, t):
    """Phase added by a plate of proper thickness t, normal z, moving with
    (vt, vz) in the plane of incidence; exterior at rest in the laboratory."""
    c = C_LIGHT
    C2 = c * c / kappa if kappa > 0 else float('inf')
    k = n_ext * om / c
    kt, kz = k * math.sin(th), k * math.cos(th)
    v2 = vt * vt + vz * vz
    if v2 == 0.0:
        om1, kt1, kz1 = om, kt, kz
    else:
        v = math.sqrt(v2)
        ut, uz = vt / v, vz / v
        g = 1.0 / math.sqrt(1.0 - v2 / C2) if C2 != float('inf') else 1.0
        kpar = kt * ut + kz * uz
        kperp_t, kperp_z = kt - kpar * ut, kz - kpar * uz
        om1 = g * (om - kpar * v)
        kpar1 = g * (kpar - (om * v / C2 if C2 != float('inf') else 0.0))
        kt1, kz1 = kperp_t + kpar1 * ut, kperp_z + kpar1 * uz
    n1 = n_of_omega(om1)
    kin_z = math.sqrt((n1 * om1 / c) ** 2 - kt1 * kt1)
    return (kin_z - kz1) * t

def main():
    c = C_LIGHT
    lam = 0.6328e-6
    om = 2 * math.pi * c / lam
    h = om * 1e-6
    n = n_of_omega(om)
    ng = n + om * (n_of_omega(om + h) - n_of_omega(om - h)) / (2 * h)
    t = 0.01
    v = 30.0          # m/s; the difference is central, so even orders cancel
    worst = 0.0
    rows = []
    for n_ext in (1.0, 1.000271):
        for kappa in (0.0, 0.9, 1.0, 1.2, n * n):
            for th_deg in (0.0, 20.0, 47.9855, 55.5):
                th = math.radians(th_deg)
                thr = math.asin(n_ext * math.sin(th) / n)
                path = t / math.cos(thr)
                cases = []
                if th_deg > 0:
                    # in its own plane: speed along the beam in the glass = v sin(th_r)
                    cases.append(('own plane', v, 0.0, v * math.sin(thr), n * ng - kappa))
                # along the beam
                cases.append(('along beam', v * math.sin(th), v * math.cos(th), v,
                              n_ext * ng - kappa * math.cos(th - thr)))
                # along its normal
                cases.append(('along normal', 0.0, v, v,
                              n_ext * ng * math.cos(th) - kappa * math.cos(thr)))
                for name, vt, vz, speed, A_form in cases:
                    d = (phase(om, th, n_ext, kappa, vt, vz, t)
                         - phase(om, th, n_ext, kappa, -vt, -vz, t)) / 2.0
                    A_num = -d * c * c / (om * path * speed)
                    err = abs(A_num - A_form)
                    worst = max(worst, err)
                    rows.append((n_ext, kappa, th_deg, name, A_form, A_num, err))
    print('n = %.6f  n_g = %.6f at 0.6328 um (Malitson form, for the check only)' % (n, ng))
    print('%-9s %-8s %-8s %-13s %-12s %-12s %s' % ('n_ext', 'kappa', 'th/deg', 'motion', 'A formula', 'A exact', 'diff'))
    for r in rows:
        if r[1] in (1.0, 1.2) and r[0] == 1.000271:
            print('%-9.6f %-8.4f %-8.4f %-13s %-12.8f %-12.8f %.1e' % r)
    print('cases checked: %d; largest |formula - exact| = %.2e' % (len(rows), worst))
    print('ALL HOLD' if worst < 5e-7 else 'MISMATCH')

if __name__ == '__main__':
    main()
