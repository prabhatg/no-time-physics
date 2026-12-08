"""Conditional reunion readout under common and locally perturbed contact profiles."""
import argparse
import csv
import os
from pathlib import Path

# Tiny dense exponentials are faster with a single BLAS thread.
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "T09"
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import eigh, expm, solve_continuous_lyapunov

GA, GB = 2/3, 1.0
ROUTES = {"blank": ("00", "000"), "staggered": ("20", "012"),
          "repeated": ("212", "120"), "sparse": ("020", "0210")}
DELTAS = (0.0, -0.25, 0.25, 1.0)


def write(out, name, rows):
    with (out / name).open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(v, ".15g") if isinstance(v, (float, np.floating))
                             else v for k, v in row.items()})


def graph(arms):
    profiles = [0.0, 0.0]
    edges = []
    for arm in arms:
        left = 0
        for digit in arm:
            site = len(profiles)
            edges.append((left, site))
            profiles.append(int(digit) / 2)
            left = site
        edges.append((left, 1))
    return np.array(profiles), edges


def balance(arms, delta):
    profile, edges = graph(arms)
    count = len(profile)
    spatial = np.zeros((count, count))
    for left, right in edges:
        spatial[left, right] = spatial[right, left] = -1
    x_a, x_b = np.zeros((3, 3)), np.zeros((3, 3))
    x_a[0, 1] = x_a[1, 0] = x_b[0, 2] = x_b[2, 0] = 1
    profile_b = profile.copy()
    if delta:
        lower_active = np.flatnonzero(profile[2 + len(arms[0]):])
        profile_b[2 + len(arms[0]) + lower_active[-1]] += delta
    h = (np.kron(spatial, np.eye(3)) + GA*np.kron(np.diag(profile), x_a)
         + GB*np.kron(np.diag(profile_b), x_b))
    port = np.eye(len(h))[3:6]
    values, vectors = eigh(h)
    bright = []
    # Exactly dark directions can make an unprojected infinite integral singular.
    groups = np.split(np.arange(len(h)), np.flatnonzero(np.diff(values) > 1e-10) + 1)
    for group in groups:
        space = vectors[:, group]
        _, singular, vh = np.linalg.svd(port @ space, full_matrices=False)
        bright.append(space @ vh[singular > 1e-10].T)
    basis = np.column_stack(bright)
    launch = basis[0]
    detector = port @ basis
    gen = -1j * basis.T @ h @ basis - 0.5 * detector.T @ detector
    integrated = solve_continuous_lyapunov(gen, -np.outer(launch, launch))
    return detector @ integrated @ detector.T, 1 - launch @ launch


def timed(arms, delta):
    """Independent full site assembly, integration from local port amplitudes."""
    n = 3 * (2 + sum(map(len, arms)))
    gen = np.zeros((n, n), dtype=complex)
    next_site = 2
    for arm_index, arm in enumerate(arms):
        path = [0, *range(next_site, next_site + len(arm)), 1]
        next_site += len(arm)
        for p, q in zip(path, path[1:]):
            for j in range(3):
                gen[3*p+j, 3*q+j] = gen[3*q+j, 3*p+j] = 1j
        active = [k for k, digit in enumerate(arm) if digit != "0"]
        for k, (site, digit) in enumerate(zip(path[1:-1], arm)):
            f = int(digit) / 2
            shift = delta if arm_index == 1 and active and k == active[-1] else 0.0
            for j, g in ((1, GA*f), (2, GB*(f+shift))):
                gen[3*site, 3*site+j] = gen[3*site+j, 3*site] = -1j*g
    for i in (3, 4, 5):
        gen[i, i] = -0.5
    nodes, weights = np.polynomial.legendre.leggauss(16)
    effect = np.zeros((3, 3, n, n), complex)
    for x, w in zip(nodes, weights):
        rows = expm(gen*((x+1)/2))[3:6]
        effect += (w/2) * np.einsum("ia,jb->ijba", rows, rows.conj())
    step = expm(gen)
    for _ in range(16):
        effect += step.conj().T @ effect @ step
        step = step @ step
    frozen = effect[:, :, 0, 0].copy(), np.linalg.norm(step[:, 0])**2
    # Post-score diagnostic: extend the same full-space integral for weakly leaking modes.
    for _ in range(6):
        effect += step.conj().T @ effect @ step
        step = step @ step
    return frozen, (effect[:, :, 0, 0], np.linalg.norm(step[:, 0])**2)


def calibration():
    rows, rates = [], {}
    for probe, g in (("A", GA), ("B", GB)):
        h = np.array([[0, g], [g, 0]])
        for duration in (0.25, 0.5, 0.75):
            psi = expm(-1j * h * duration)[:, 0]
            cross = psi[1] * psi[0].conj()
            q = -2 * cross.imag
            if duration == 0.25:
                rates[probe] = np.arcsin(q) / (2*duration)
            predicted_q = np.sin(2*rates[probe]*duration)
            rows.append(dict(probe=probe, duration=duration, fit=int(duration == 0.25),
                             population=abs(psi[1])**2, x=2*cross.real, q=q,
                             g_fit=rates[probe], q_pred=predicted_q, q_error=q-predicted_q))
    return rows, rates


def plot(out, results, rates):
    ratio = rates["B"] / rates["A"]
    fig, (ax, right) = plt.subplots(1, 2, figsize=(9, 4))
    fig.subplots_adjust(left=.10, bottom=.18, right=.98, wspace=.40)
    pure = [r for r in results if r["delta"] == 0]
    hi = max(r["q_A"] for r in pure) * 1.1
    x = np.linspace(0, hi, 120)
    ax.plot(x, x*ratio, color="#2d5777", label="Common profile")
    ax.plot(x, np.sin(ratio*np.arcsin(x)), "--", color="#b2580e", label="Isolated-probe law")
    ax.scatter([r["q_A"] for r in pure], [r["q_B"] for r in pure],
               s=32, color="#171c1f", zorder=3, label="Collected probes")
    ax.set(xlabel="A signed reading", ylabel="B signed reading")
    ax.legend(frameon=False, fontsize=8)
    for name, marker in (("staggered", "o"), ("repeated", "^"), ("sparse", "s")):
        subset = sorted((r for r in results if r["route"] == name), key=lambda r: r["delta"])
        right.plot([r["delta"] for r in subset], [r["q_B_error_bright"] for r in subset],
                   marker=marker, label=name)
    right.axhline(0, color="#808080", lw=.8, zorder=0)
    right.set(xlabel="Local B profile shift δ", ylabel="B reading minus bright prediction")
    right.legend(frameon=False, fontsize=8)
    fig.savefig(out / "T09_profiles.svg", metadata={"Date": None})
    plt.close(fig)


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    rest, rates = calibration()
    ratio = rates["B"] / rates["A"]
    rows, matrices, checks, refinement = [], [], [], []

    def check(scope, label, value, relation, limit):
        ok = value < limit if relation == "<" else value > limit
        checks.append(dict(scope=scope, test=label, value=value, relation=relation,
                           threshold=limit, passed=int(ok)))

    check("rest", "held_out_signed_reading_error",
          max(abs(r["q_error"]) for r in rest if not r["fit"]), "<", 1e-10)
    for name, arms in ROUTES.items():
        for delta in ((0.,) if name == "blank" else DELTAS):
            rho, dark = balance(arms, delta)
            (bench, remaining), (extended, extended_survival) = timed(arms, delta)
            refinement.append(dict(route=name, delta=delta, frozen_duration=65536,
                                   frozen_max_abs_error=np.max(abs(bench-rho)),
                                   frozen_survival=remaining, extended_duration=4194304,
                                   extended_max_abs_error=np.max(abs(extended-rho)),
                                   extended_survival=extended_survival))
            mass = rho.trace().real
            norm = rho/mass
            qa, qb = -2*norm[1:, 0].imag
            xa, xb = 2*norm[1:, 0].real
            pa, pb = norm.diagonal()[1:].real
            # Allow zero up to floating point roundoff on the blank control.
            limit = np.sin(np.pi*rates["A"]/(2*max(rates.values())))
            in_domain = -1e-14 <= qa <= limit + 1e-14
            d_a = np.arcsin(np.clip(qa, 0, limit))/(2*rates["A"]) if in_domain else None
            qb_rest = np.sin(2*rates["B"]*d_a) if in_domain else None
            row = dict(route=name, upper=arms[0], lower=arms[1], delta=delta, mass=mass,
                       dark_mass=dark, timed_survival=remaining, p_A=pa, p_B=pb,
                       x_A=xa, x_B=xb, q_A=qa, q_B=qb, q_B_bright=ratio*qa,
                       q_B_error_bright=qb-ratio*qa, x_B_error_bright=xb-ratio*xa,
                       p_B_error_bright=pb-ratio**2*pa, in_rest_domain=int(in_domain),
                       d_A_rest=d_a, q_B_rest=qb_rest,
                       q_B_error_rest=(qb-qb_rest if in_domain else None),
                       p_A_rest=(np.sin(rates["A"]*d_a)**2 if in_domain else None),
                       p_B_rest=(np.sin(rates["B"]*d_a)**2 if in_domain else None))
            rows.append(row)
            for i in range(3):
                for j in range(3):
                    matrices.append(dict(route=name, delta=delta, row=i, col=j,
                                         real=rho[i,j].real, imag=rho[i,j].imag,
                                         timed_real=bench[i,j].real, timed_imag=bench[i,j].imag,
                                         extended_real=extended[i,j].real, extended_imag=extended[i,j].imag))
            scope = f"{name}/{delta:g}"
            check(scope, "full_port_benchmark", np.max(abs(bench-rho)), "<", 1e-7)
            check(scope, "balance_mass", abs(mass+dark-1), "<", 1e-8)
            check(scope, "timed_mass", abs(bench.trace().real+remaining-1), "<", 1e-8)
            check(scope, "hermiticity", np.max(abs(rho-rho.conj().T)), "<", 1e-9)
            check(scope, "minimum_eigenvalue", np.linalg.eigvalsh(rho).min(), ">", -1e-9)
            if delta == 0:
                check(scope, "common_profile_residual",
                      max(abs(row[k]) for k in ("q_B_error_bright", "x_B_error_bright",
                                                "p_B_error_bright")), "<", 1e-9)
            if name == "blank":
                check(scope, "all_probe_readings", max(abs(norm[1:]).flat), "<", 1e-9)
    pure = [r for r in rows if not r["delta"] and r["route"] != "blank"]
    check("proportional", "positive_response", max(abs(r["q_A"]) for r in pure), ">", .15)
    on_branch = [r for r in pure if r["in_rest_domain"]]
    check("proportional", "isolated_clock_law_miss",
          max((abs(r["q_B_error_rest"]) for r in on_branch), default=0), ">", .001)
    check("perturbed", "quarter_shift_breaks_signed_ratio",
          max(abs(r["q_B_error_bright"]) for r in rows if r["delta"] == .25), ">", .01)
    for name, data in (("calibration.csv", rest), ("readings.csv", rows),
                       ("density.csv", matrices), ("checks.csv", checks),
                       ("refinement.csv", refinement)):
        write(out, name, data)
    plot(out, rows, rates)
    print(f"{sum(c['passed'] for c in checks)}/{len(checks)} checks passed")
    for c in checks:
        if not c["passed"]:
            print("Frozen miss:", c)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent)
    run(parser.parse_args().out)
