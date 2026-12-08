"""Weak local clocks on the finite-gated two-arm apparatus; no fitting to route data."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.linalg import expm
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt

HOPS = (0.55, 0.8, 1.0)
GATES = (6, 12, 24)
EPSILONS = (0.08, 0.04, 0.02, 0.01, 0.005, 0.0025)
ROUTES = {"upper": (2,), "lower": (5,), "colocated": (3, 6), "blank": ()}
A_SITES = (3, 6)
SOURCE, PORT = 0, 1
N_POS = 8
FINE = 128


def write_rows(out, filename, rows):
    with (out / filename).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, rows[0], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: f"{val:.15g}" if isinstance(val, (float, np.floating)) else val
                             for key, val in row.items()})


def spatial_hamiltonian(hop):
    h = np.zeros((N_POS, N_POS))
    for sites, strength in [((SOURCE, 2, 3, 4, PORT), 1), ((SOURCE, 5, 6, 7, PORT), hop)]:
        for left, right in zip(sites, sites[1:]):
            h[left, right] = h[right, left] = -strength
    return h


def trajectory(generator, launch, duration, resolution):
    """Uniform samples including both gates; matrix power acts on a ket."""
    n = duration * resolution
    step = expm(generator / resolution)
    values = np.empty((n + 1, len(launch)), dtype=complex)
    values[0] = launch
    for i in range(n):
        values[i + 1] = step @ values[i]
    return values


def rest_calibration(epsilon):
    rows = []
    slopes = []
    for probe, g in (("A", epsilon * 2 / 3), ("B", epsilon)):
        exchange = np.array([[0, g], [g, 0]])
        def reading(u):
            state = expm(-1j * u * exchange)[:, 0]
            return -2 * (state[1] * state[0].conj()).imag
        q = reading(0.5)
        slope = np.arcsin(q) / 0.5
        slopes.append(slope)
        rows.append(dict(epsilon=epsilon, probe=probe, g=g, u_cal=0.5, Q_cal=q,
                         fitted_slope=slope, u_check=1.25, Q_check=reading(1.25),
                         Q_check_predicted=np.sin(slope * 1.25)))
    return slopes, rows


def clock_trajectory(hop, b_sites, epsilon, duration, resolution):
    # Ordering is position, then internal S/A/B.
    h = np.kron(spatial_hamiltonian(hop), np.eye(3))
    for j, sites, g in ((1, A_SITES, epsilon * 2 / 3), (2, b_sites, epsilon)):
        for k in sites:
            h[3*k, 3*k+j] = h[3*k+j, 3*k] = g
    generator = -1j * h
    for j in range(3 * PORT, 3 * PORT + 3):
        generator[j, j] -= 0.5
    launch = np.eye(3 * N_POS)[3 * SOURCE]
    return trajectory(generator, launch, duration, resolution)


def clock_readout(states, duration, resolution, slopes):
    stop = duration * resolution
    port = states[:stop+1, 3*PORT:3*PORT+3]
    rho = simpson(port[:, :, None] * port[:, None, :].conj(), dx=1 / resolution, axis=0)
    mass = rho.trace().real
    rho = rho / mass
    qa, qb = -2 * rho[1:, 0].imag
    return (dict(delivered=mass, survival=np.sum(abs(states[stop])**2), p_A=rho[1, 1].real,
                 p_B=rho[2, 2].real, X_A=2*rho[1, 0].real, Q_A=qa, X_B=2*rho[2, 0].real,
                 Q_B=qb, T_A=qa/slopes[0], T_B=qb/slopes[1]), rho * mass)


def benchmark(hop, duration, resolution):
    """Spatial graph only. Adjoint evolution encodes eventual detection before the gate."""
    k = -1j * spatial_hamiltonian(hop)
    k[PORT, PORT] -= 0.5
    s = trajectory(k, np.eye(N_POS)[SOURCE], duration, resolution)
    adjoint = trajectory(k.conj().T, s[-1], duration, resolution)[::-1]
    mass = 1 - np.sum(abs(s[-1])**2)
    raw = simpson(abs(s)**2, dx=1/resolution, axis=0)
    correction = simpson((adjoint.conj() * s).real, dx=1/resolution, axis=0)
    return mass, raw, correction


def profile_prediction(spatial_result, sites):
    mass, raw, correction = spatial_result
    occupation = sum(raw[i] for i in sites)
    excluded = sum(correction[i] for i in sites)
    return occupation, excluded, (occupation - excluded) / mass


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    slopes, calibrations = {}, []
    for eps in EPSILONS:
        slopes[eps], rows = rest_calibration(eps)
        calibrations.extend(rows)
    readings, densities, weak, refs, tab = [], [], [], {}, {}
    for hop in HOPS:
        for gate in GATES:
            spatial = benchmark(hop, gate, FINE)
            for label, b_sites in ROUTES.items():
                for j, sites in (("A", A_SITES), ("B", b_sites)):
                    occupation, correction, value = profile_prediction(spatial, sites)
                    refs[hop, gate, label, j] = value
                    weak.append(dict(hop=hop, gate=gate, route=label, probe=j,
                                     unprobed_delivery=spatial[0], occupation=occupation,
                                     survivor_correction=correction, conditional_exposure=value))
        for label, b_sites in ROUTES.items():
            for eps in EPSILONS:
                states = clock_trajectory(hop, b_sites, eps, max(GATES), FINE)
                for gate in GATES:
                    score, matrix = clock_readout(states, gate, FINE, slopes[eps])
                    meta = dict(hop=hop, gate=gate, route=label, epsilon=eps)
                    readings.append({**meta, **score})
                    tab[hop, gate, label, eps] = score
                    for i, row in enumerate(matrix):
                        for j, v in enumerate(row):
                            densities.append(dict(**meta, row=i, col=j, real=v.real, imag=v.imag))
    hop, gate, eps = HOPS[0], 12, min(EPSILONS)
    checks, refinement = [], []
    def check(name, value, relation, limit):
        passed = value < limit if relation == "<" else value > limit
        checks.append(dict(test=name, value=value, relation=relation, limit=limit, passed=int(passed)))
    for j, limit, relation in (("A", 1e-10, "<"), ("B", .05, ">")):
        check("limit_pair_" + j, abs(refs[hop, gate, "upper", j] - refs[hop, gate, "lower", j]),
              relation, limit)
        check("weak_pair_" + j,
              abs(tab[hop, gate, "upper", eps]["T_" + j] - tab[hop, gate, "lower", eps]["T_" + j]),
              relation, .002 if j == "A" else limit)
    for label in ("upper", "lower"):
        row = tab[hop, gate, label, eps]
        check("probability_" + label, abs(row["delivered"] + row["survival"] - 1), "<", 1e-7)
        for j in ("A", "B"):
            check("benchmark_" + label + "_" + j,
                  abs(row["T_" + j] - refs[hop, gate, label, j]), "<", .002)
        for res in (32, 64, 128):
            states = clock_trajectory(hop, ROUTES[label], eps, gate, res)
            measured, _ = clock_readout(states, gate, res, slopes[eps])
            spatial = benchmark(hop, gate, res)
            for j, sites in (("A", A_SITES), ("B", ROUTES[label])):
                predicted = profile_prediction(spatial, sites)[2]
                error_read = abs(measured["T_" + j] - row["T_" + j])
                error_pred = abs(predicted - refs[hop, gate, label, j])
                refinement.append(dict(route=label, probe=j, steps_per_unit=res,
                                       reading=measured["T_" + j], prediction=predicted,
                                       reading_error=error_read, prediction_error=error_pred))
                if res < FINE:
                    check(f"refine_{label}_{j}_{res}", max(error_read, error_pred), "<", 1e-7)
    check("symmetric_B", abs(tab[1., gate, "upper", eps]["T_B"] -
                             tab[1., gate, "lower", eps]["T_B"]), "<", 1e-9)
    co = tab[hop, gate, "colocated", eps]
    check("colocated_nonzero", min(abs(co["T_A"]), abs(co["T_B"])), ">", .05)
    check("colocated_match", abs(co["T_A"] - co["T_B"]), "<", 1e-9)
    check("blank_B", abs(tab[hop, gate, "blank", eps]["T_B"]), "<", 1e-9)
    for name, table in (("calibration.csv", calibrations), ("benchmark.csv", weak),
                        ("readings.csv", readings), ("density.csv", densities),
                        ("refinement.csv", refinement), ("checks.csv", checks)):
        write_rows(out, name, table)
    plot(out, refs, tab, hop, gate)
    print(f"{sum(c['passed'] for c in checks)}/{len(checks)} checks passed")


def plot(out, refs, tab, hop, gate):
    plt.rcParams.update({"svg.hashsalt": "T10-weak-local-probes", "font.size": 10})
    fig, (left, right) = plt.subplots(1, 2, figsize=(9, 3.6), constrained_layout=True)
    colors = {"A": "#184e77", "B": "#a54621"}
    for j in ("A", "B"):
        for route, mark in (("upper", "o"), ("lower", "s")):
            values = [tab[hop, gate, route, e]["T_" + j] for e in EPSILONS]
            left.plot(EPSILONS, values, color=colors[j], marker=mark, fillstyle=("full" if route=="upper" else "none"),
                      linestyle="-" if route=="upper" else "--", label=f"{j}, {route} B")
            left.plot(0, refs[hop, gate, route, j], marker="x", color=colors[j])
    left.set(xlabel="Exchange scale ε (units of J)", ylabel="Calibrated reading (ℏ/J)",
             title="Response toward zero coupling")
    left.legend(frameon=False, fontsize=8)
    for j in ("A", "B"):
        for h, style in zip(HOPS, ("-", "--", ":")):
            diff = [refs[h, g, "upper", j] - refs[h, g, "lower", j] for g in GATES]
            right.plot(GATES, diff, color=colors[j], linestyle=style, marker="o",
                       label=f"{j}, h={h:g}")
    right.set(xlabel="Collection gate (ℏ/J)", ylabel="Upper B minus lower B route (ℏ/J)",
              title="Spatial prediction at zero coupling", xticks=GATES)
    right.legend(frameon=False, fontsize=8, ncol=2)
    fig.savefig(out / "T10_weak_response.svg", metadata={"Date": None})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
