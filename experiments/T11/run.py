"""Replay T11. All times, energies and rates use hbar = J = 1."""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import eigh, expm, solve_continuous_lyapunov

ROUTES = [(2, 2), (2, 3), (3, 4)]
STRENGTHS = {"A": 2/3, "B": 1.0}
GATES = {"narrow": (0.99, 1.01), "full": (0., np.inf)}


def table(directory, name, rows):
    with (directory / name).open("w", newline="") as out:
        listing = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
        listing.writeheader()
        for row in rows:
            listing.writerow({k: (format(v, ".14g") if isinstance(v, (float, np.floating)) else v)
                              for k, v in row.items()})


def observable(matrix):
    mass = matrix.trace().real
    rho = matrix / mass
    population = rho[1, 1].real
    q = -2*rho[1, 0].imag
    return mass, population, complex(1-2*population, q), 2*rho[1, 0].real


def isolated(strength, time):
    h = np.array([[0., strength], [strength, 0.]])
    state = expm(-1j*h*time)[:, 0]
    return observable(np.outer(state, state.conj()))


def two_state_generator(arms, strength):
    # Position basis is source, port, upper interior, lower interior.
    n = 2 + sum(arms)
    h = np.zeros((2*n, 2*n))
    for node in range(n):
        h[2*node, 2*node+1] = h[2*node+1, 2*node] = strength
    first = 2
    for length in arms:
        path = [0, *range(first, first+length), 1]
        for left, right in zip(path[:-1], path[1:]):
            for level in (0, 1):
                i, j = 2*left+level, 2*right+level
                h[i, j] = h[j, i] = -1.
        first += length
    port = np.eye(2*n)[2:4]
    # Retain all port-visible eigenvectors, allowing energy degeneracies.
    energies, vectors = eigh(h)
    bright_blocks = []
    for group in np.split(np.arange(2*n), np.flatnonzero(np.diff(energies) > 1e-10)+1):
        basis = vectors[:, group]
        _, singular, vh = np.linalg.svd(port @ basis, full_matrices=False)
        bright_blocks.append(basis @ vh[singular > 1e-10].T)
    bright = np.column_stack(bright_blocks)
    detector = port @ bright
    k = -1j*(bright.T @ h @ bright) - 0.5*(detector.T @ detector)
    assert np.max(np.linalg.eigvals(k).real) < -1e-9
    launch = bright[0, :]
    total = solve_continuous_lyapunov(k, -np.outer(launch, launch))
    return k, detector, total, 1.-np.vdot(launch, launch).real


def collect(generator, gate):
    k, detector, total, dark = generator
    start, end = gate
    left = expm(k*start)
    integral = left @ total @ left.conj().T
    if np.isfinite(end):
        right = expm(k*end)
        integral -= right @ total @ right.conj().T
    return detector @ integral @ detector.T, dark


def spinless(arms, gate, fitted, order):
    # Alternate basis: ring sites 0..n-1, port 0, source d.
    n = 2 + sum(arms)
    d = arms[0] + 1
    k = 1j*(np.roll(np.eye(n), 1, axis=0) + np.roll(np.eye(n), -1, axis=0))
    k[0, 0] -= 0.5
    # Reflection through the port splits the cycle into visible even waves
    # and invisible odd waves. The even part has the same port amplitude.
    state = np.zeros(n, complex)
    state[d] += 0.5
    state[-d] += 0.5
    dark = 1.-np.vdot(state, state).real
    start, end = gate
    state = expm(k*start) @ state
    width = min(end-start, 1.)
    nodes, weights = np.polynomial.legendre.leggauss(order)
    offsets = (nodes+1)*width/2
    weights = weights*width/2
    port_rows = np.array([expm(k*offset)[0] for offset in offsets])
    step = expm(k*width)
    total = np.zeros(3, complex)
    bins = []
    frequencies = 2*np.array([0., fitted["A"], fitted["B"]])
    count = 0
    while start < end and count < 16384:
        weights_at_port = weights*abs(port_rows @ state)**2
        sums = np.exp(1j*np.outer(frequencies, start+offsets)) @ weights_at_port
        bins.append(dict(start=start, stop=start+width, mass=sums[0].real,
                         A_real=sums[1].real, A_imag=sums[1].imag,
                         B_real=sums[2].real, B_imag=sums[2].imag))
        total += sums
        state = step @ state
        start += width
        count += 1
        if np.isfinite(end) or np.vdot(state, state).real < 1e-13:
            break
    return total, np.vdot(state, state).real, dark, bins


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    calib, observed, moments, bins, predicted, checks = [], [], [], [], [], []
    def check(case, test, value, relation, limit):
        passed = value < limit if relation == "<" else value > limit
        checks.append(dict(case=case, test=test, value=value, relation=relation,
                           limit=limit, passed=int(passed)))
    fitted = {}
    for label, strength in STRENGTHS.items():
        m, p, c, x = isolated(strength, .25)
        fitted[label] = np.angle(c)/.5
        for u in (.25, 0., 1., 3.):
            mass, pop, c, x = isolated(strength, u)
            residual = abs(c-np.exp(2j*fitted[label]*u))
            calib.append(dict(probe=label, role="fit" if u == .25 else "validate",
                              duration=u, mass=mass, P=pop, Z=c.real, Q=c.imag, X=x,
                              fitted_g=fitted[label], absolute_error=residual))
            if u != .25:
                check(f"{label}@{u}", "rest_transfer", residual, "<", 1e-10)
    broad_losses = []
    for arms in ROUTES:
        route = f"{arms[0]}_{arms[1]}"
        generators = {j: two_state_generator(arms, g) for j, g in STRENGTHS.items()}
        for name, gate in GATES.items():
            case = f"{route}_{name}"
            high, tail, spin_dark, by_bin = spinless(arms, gate, fitted, 20)
            low, _, _, _ = spinless(arms, gate, fitted, 12)
            bins.extend(dict(route=route, gate=name, **entry) for entry in by_bin)
            check(case, "quadrature_refinement", np.max(abs(high/high[0]-low/low[0])), "<", 1e-9)
            if name == "full":
                check(case, "omitted_bright_mass", tail, "<", 1e-12)
                check(case, "spinless_accounting", abs(1-high[0].real-spin_dark), "<", 1e-9)
            c = {}
            mass_by_probe = {}
            for index, j in enumerate(("A", "B"), 1):
                mat, dark = collect(generators[j], gate)
                mass, p, c[j], x = observable(mat)
                mass_by_probe[j] = mass
                est = high[index]/high[0]
                moments.append(dict(route=route, gate=name, probe=j, spinless_mass=high[0].real,
                                    dark_mass=spin_dark, visible_mass_after_last_bin=tail,
                                    moment_real=est.real, moment_imag=est.imag,
                                    last_time=by_bin[-1]["stop"], error=abs(c[j]-est)))
                observed.append(dict(route=route, gate=name, probe=j, mass=mass, dark_mass=dark,
                                     P=p, Z=c[j].real, Q=c[j].imag, X=x, radius=abs(c[j]),
                                     radius_loss=1-abs(c[j]),
                                     **{f"raw_{a}{b}_{part}": getattr(mat[a,b], part)
                                        for a in (0,1) for b in (0,1) for part in ("real","imag")}))
                check(case+"_"+j, "moment_error", abs(c[j]-est), "<", 1e-8)
                check(case+"_"+j, "spinless_mass_error", abs(high[0].real-mass), "<", 1e-9)
                check(case+"_"+j, "min_conditional_eigenvalue", np.linalg.eigvalsh(mat/mass).min(), ">", -1e-9)
                check(case+"_"+j, "abs_X", abs(x), "<", 1e-9)
                if name == "full":
                    check(case+"_"+j, "mass_accounting", abs(1-mass-dark), "<", 1e-9)
                else:
                    check(case+"_"+j, "narrow_radius_loss", 1-abs(c[j]), "<", .001)
                    check(case+"_"+j, "positive_gate_mass", mass, ">", 1e-8)
            check(case, "mass_same", abs(mass_by_probe["A"]-mass_by_probe["B"]), "<", 1e-9)
            t_a = np.angle(c["A"])/(2*fitted["A"])
            single = np.exp(2j*fitted["B"]*t_a)
            err = abs(c["B"]-single)
            predicted.append(dict(route=route, gate=name, inferred_A_principal=t_a,
                                  single_B_real=single.real, single_B_imag=single.imag,
                                  observed_B_real=c["B"].real, observed_B_imag=c["B"].imag,
                                  absolute_error=err, mass=mass_by_probe["B"]))
            if name == "narrow":
                check(case, "A_to_B_single_duration", err, "<", .001)
            else:
                broad_losses.append(min(1-abs(z) for z in c.values()))
    check("full", "routes_with_both_radius_losses_above_0.10",
          sum(loss > .1 for loss in broad_losses), ">", 1)
    m, _ = collect(two_state_generator((2,3), 0.), GATES["full"])
    _, _, control_c, _ = observable(m)
    check("2_3_full_off", "exchange_off_error", abs(control_c-1), "<", 1e-9)
    for filename, rows in (("calibration",calib),("readings",observed),
                           ("spinless_moments",moments),("arrival_bins",bins),
                           ("single_duration",predicted),("checks",checks)):
        table(out, filename+".csv", rows)
    plt.rcParams["svg.hashsalt"] = "T11"
    fig, ax = plt.subplots(figsize=(6.3,5.0), layout="constrained")
    angle = np.linspace(0,2*np.pi,361)
    ax.plot(np.cos(angle),np.sin(angle),color="#888888",lw=1,label="Sharp duration")
    colors = {"A":"#004b86","B":"#b34712"}
    for name, marker in [("full","o"),("narrow","^")]:
        for j in ("A","B"):
            points = [r for r in observed if r["gate"] == name and r["probe"] == j]
            ax.scatter([r["Z"] for r in points],[r["Q"] for r in points],color=colors[j],
                       marker=marker,s=60,label=f"{j}, {name} collection")
    ax.set(xlabel="Z = 1 − 2P (dimensionless)", ylabel="Q (dimensionless)",
           title="Clock readings from three routes", aspect="equal", xlim=(-1.15,1.15),ylim=(-1.15,1.15))
    ax.legend(loc="lower left",fontsize=8)
    fig.savefig(out/"T11_clock_readings.svg",metadata={"Date":None})
    plt.close(fig)
    print(f"{sum(r['passed'] for r in checks)} of {len(checks)} protocol checks passed")
    return all(r["passed"] for r in checks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    # A scientific miss is retained in checks.csv; the calculation succeeded.
    main(args.out)
