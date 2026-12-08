"""Measure local displacement crossings on the charged and neutral rings."""
import csv
from math import pi, sin, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

SITES = 48
MODES = (1, 2, 6, 12, 18)
TOLERANCE = 2e-7


def fields(u, spacing, speed, gap):
    """Local strain and periodic Gauss law, using units e*n0/epsilon0=1."""
    difference = u - np.roll(u, 1)
    strain = difference / spacing
    elastic = speed**2 * (np.roll(strain, -1) - strain) / spacing
    # E_j-E_(j-1) = a * charge_j. Neutrality follows by periodicity.
    field = np.cumsum(spacing * strain)
    field -= np.mean(field)
    return elastic - gap**2 * field


def crossing(mode, spacing, speed, gap):
    displacement = np.cos(2 * pi * mode * np.arange(SITES) / SITES)
    state = np.r_[displacement, np.zeros(SITES)]

    def equations(t, x):
        return np.r_[x[SITES:], fields(x[:SITES], spacing, speed, gap)]

    def down(t, x):
        return x[0]

    down.direction = -1
    down.terminal = True
    sol = solve_ivp(equations, (0., 30.), state, method="DOP853", events=down,
                    atol=2e-12, rtol=1e-11, max_step=0.5)
    if not sol.success or len(sol.t_events[0]) != 1:
        raise RuntimeError(f"Missing crossing for mode {mode}: {sol.message}")
    return sol.t_events[0][0]


def lattice_factor(mode):
    return 4 * sin(pi * mode / SITES)**2


def observations():
    rows = []
    reference = sqrt(lattice_factor(1))
    for material, speed_ratio, gap in (("neutral", 1., 0.), ("charged", 0.8, 0.6 * reference)):
        for spacing in (1., 2.):
            speed = spacing * speed_ratio
            assert np.max(np.abs(fields(np.ones(SITES), spacing, speed, gap))) == 0
            times = {m: crossing(m, spacing, speed, gap) for m in MODES}
            squared = [(pi / (2 * times[m]))**2 for m in (1, 2)]
            inferred_speed_sq = (squared[1] - squared[0]) / (lattice_factor(2) - lattice_factor(1))
            inferred_gap_sq = squared[0] - inferred_speed_sq * lattice_factor(1)
            for m in MODES:
                measured = times[1] / times[m]
                predicted = sqrt(gap**2 + speed_ratio**2 * lattice_factor(m)) / reference
                transfer = sqrt((inferred_gap_sq + inferred_speed_sq * lattice_factor(m)) / squared[0])
                rows.append(dict(material=material, spacing=spacing, circumference=SITES * spacing,
                                 speed=speed, gap=gap, mode=m, first_crossing=times[m],
                                 observed_ratio=measured, spectral_ratio=predicted,
                                 two_mode_prediction=transfer, continuum_rival_ratio=m,
                                 inferred_gap_squared=inferred_gap_sq,
                                 inferred_speed_over_spacing_squared=inferred_speed_sq))
    return rows


def check(rows):
    at = {(r["material"], r["spacing"], r["mode"]): r for r in rows}
    for r in rows:
        ratio = r["observed_ratio"]
        assert abs(ratio - r["spectral_ratio"]) < TOLERANCE
        assert abs(ratio - r["two_mode_prediction"]) < TOLERANCE
        assert abs(ratio - at[r["material"], 1., r["mode"]]["observed_ratio"]) < TOLERANCE
    for spacing in (1., 2.):
        assert abs(at["neutral", spacing, 1]["first_crossing"] -
                   at["charged", spacing, 1]["first_crossing"]) < TOLERANCE
        assert at["neutral", spacing, 6]["observed_ratio"] - at["charged", spacing, 6]["observed_ratio"] > .5
        assert 18 - at["neutral", spacing, 18]["observed_ratio"] > 1


if __name__ == "__main__":
    readings = observations()
    check(readings)
    with Path(sys.argv[1]).open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=readings[0].keys())
        writer.writeheader()
        writer.writerows(readings)
