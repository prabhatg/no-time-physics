"""Select two finite-receiver routes using A alone, then score a frozen pair."""
import argparse
import csv
import hashlib
from itertools import product
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True
import numpy as np
from scipy.linalg import eigh, expm
from scipy.sparse.linalg import expm_multiply

from apparatus import dense_model, sparse_model

TARGET = 1/5
LENGTH = 32
GATE = 16
ROOT = Path(__file__).resolve().parent


def save(path, columns, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(x, ".17g") if isinstance(x, (float, np.floating)) else x
                             for k, x in row.items()})


def sector(upper, lower, v, connected=True):
    h, first = dense_model(upper, lower, v, LENGTH, connected=connected)
    energies, basis = eigh(h)
    psi = basis @ (np.exp(-1j * energies * GATE) * basis[0].conj())
    return psi, psi.reshape((-1, 3))[first:]


def calibrate(out):
    rows, rates = [], {}
    for name, exchange in (("A", 2/3), ("B", 1.)):
        samples = []
        for u in (0., .25, .5):
            state = expm((-1j*u)*np.array([[0., exchange], [exchange, 0.]]))[:, 0]
            coherence = state[1]*state[0].conj()
            samples.append((u, -2*coherence.imag, 2*coherence.real, abs(state[1])**2))
        g = np.arcsin(samples[1][1]) / (2*samples[1][0])
        rates[name] = g
        for u, q, x, pop in samples:
            rows.append(dict(probe=name, u=u, Q=q, X=x, population=pop, fit_rate=g,
                             rest_fit_residual=q-np.sin(2*g*u)))
    save(out/"calibration.csv", list(rows[0]), rows)
    u_a = np.arcsin(TARGET) / (2*rates["A"])
    return u_a, np.sin(2*rates["B"]*u_a)


def candidates():
    words = ("AB.", "A.B", ".AB", "BA.", "B.A", ".BA", "AB", "BA")
    seen = {tuple(sorted(p)) for p in (("AB", "AB."), ("AB", ".BA"))}
    for upper, lower in [("A.B", "AB."), ("A.B", ".BA"), *product(words, repeat=2)]:
        key = tuple(sorted((upper, lower)))
        if key not in seen and max(len(upper), len(lower)) >= 3:
            seen.add(key)
            yield upper, lower


def crossing_grid(residuals):
    for i in range(len(residuals)-1):
        if residuals[i]*residuals[i+1] < 0:
            yield i, i+1
        elif i > 0 and residuals[i] == 0 and residuals[i-1]*residuals[i+1] < 0:
            yield i-1, i+1


def select(out):
    if (out/"locked.csv").exists():
        raise ValueError("Selection output already contains locked.csv. Use a fresh output directory.")
    u_a, forecast = calibrate(out)
    trace, locks = [], []
    grid = [i/100 for i in range(30, 201, 5)]
    for family, (upper, lower) in enumerate(candidates(), 1):
        def observe(v, step):
            # Compute acceptance and A only. The B amplitude contributes to total mass.
            _, chain = sector(upper, lower, v)
            m = np.vdot(chain, chain).real
            q = -2*np.vdot(chain[:, 0], chain[:, 1]).imag/m if m > 1e-12 else np.nan
            trace.append(dict(family=family, upper=upper, lower=lower, step=step, v=v,
                              Q_A=q, mass=m, residual=q-TARGET))
            return q, m

        residuals = [observe(v, "grid")[0]-TARGET for v in grid]
        for lo_index, hi_index in crossing_grid(residuals):
            lo, hi = grid[lo_index], grid[hi_index]
            rlo = residuals[lo_index]
            while hi-lo >= 2e-12:
                mid = (lo+hi)/2
                rm = observe(mid, "bisect")[0]-TARGET
                if rm == 0.:
                    # Exact floating midpoint: shrink symmetrically while retaining bracketing.
                    half_step = (hi-lo)/4
                    left, right = mid-half_step, mid+half_step
                    q_left = observe(left, "exact_mid_neighbor")[0]-TARGET
                    q_right = observe(right, "exact_mid_neighbor")[0]-TARGET
                    if q_left*q_right >= 0:
                        raise ArithmeticError("Unresolved sign at an exactly equal floating midpoint")
                    lo, hi, rlo = left, right, q_left
                elif rm*rlo < 0:
                    hi = mid
                else:
                    lo, rlo = mid, rm
            v = (lo+hi)/2
            q, m = observe(v, "candidate")
            if abs(q-TARGET) <= 1e-9 and m >= .05:
                locks.append(dict(route=f"R{len(locks)+1}", upper=upper, lower=lower, v=v,
                                  grid_lo=grid[lo_index], grid_hi=grid[hi_index], fine_lo=lo,
                                  fine_hi=hi, Q_A=q, mass=m, u_A=u_a, predicted_Q_B=forecast))
                break
        if len(locks) == 2:
            break
    save(out/"selection_A_only.csv", list(trace[0]), trace)
    columns = "route upper lower v grid_lo grid_hi fine_lo fine_hi Q_A mass u_A predicted_Q_B".split()
    lock = out/"locked.csv"
    save(lock, columns, locks)
    (out/"lock.sha256").write_text(hashlib.sha256(lock.read_bytes()).hexdigest()+"  locked.csv\n")
    print(f"Locked {len(locks)} route(s).")
    if len(locks) != 2:
        raise RuntimeError("Frozen bank exhausted before two routes qualified")


def draw(rows, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    matplotlib.rcParams.update({"svg.hashsalt": "T12", "svg.fonttype": "none"})
    fig, ax = plt.subplots(figsize=(7, 3.4), layout="constrained")
    y = np.arange(len(rows))
    ax.scatter([r["Q_A"] for r in rows], y+.07, marker="o", s=55, label="Measured A")
    ax.scatter([r["Q_B"] for r in rows], y-.07, marker="s", s=55, label="Measured B")
    ax.axvline(rows[0]["predicted_Q_B"], linestyle="--", color="0.3",
               label="B predicted from A")
    ax.set(yticks=y, yticklabels=[f'{r["route"]}   {r["upper"]} / {r["lower"]}' for r in rows],
           ylim=(1.5, -.5), xlabel="Signed source–probe quadrature (dimensionless)")
    ax.legend(loc="best", fontsize=9)
    fig.savefig(out/"T12.svg", metadata={"Date": None})
    plt.close(fig)


def score(lock, out):
    expected = (lock.parent/"lock.sha256").read_text().split()[0]
    if hashlib.sha256(lock.read_bytes()).hexdigest() != expected:
        raise ValueError("Locked input checksum mismatch")
    with lock.open() as f:
        routes = list(csv.DictReader(f))
    if [r["route"] for r in routes] != ["R1", "R2"]:
        raise ValueError("A complete locked pair is required")
    rows, matrices, controls, primary = [], [], [], []

    def test(dest, case, name, value, relation, limit):
        compare = {"<": np.less, ">": np.greater, "<=": np.less_equal, ">=": np.greater_equal}
        dest.append(dict(case=case, test=name, value=value, relation=relation, limit=limit,
                         passed=int(compare[relation](value,limit))))

    for row in routes:
        route, upper, lower = (row[k] for k in ("route", "upper", "lower"))
        v, forecast = float(row["v"]), float(row["predicted_Q_B"])
        psi, chain = sector(upper, lower, v)
        h = sparse_model(upper, lower, v, LENGTH)
        launch = np.zeros(h.shape[0], complex)
        launch[0] = 1
        psi_2 = expm_multiply((-1j*GATE)*h, launch, traceA=0.)
        chain_2 = psi_2.reshape((-1,3))[-LENGTH:]
        d, d2 = chain.T @ chain.conj(), chain_2.T @ chain_2.conj()
        m = np.trace(d).real
        rho = d/m
        reading = dict(route=route, upper=upper, lower=lower, v=v, mass=m)
        for j, letter in ((1,"A"), (2,"B")):
            reading.update({f"Q_{letter}": -2*rho[j,0].imag, f"X_{letter}": 2*rho[j,0].real,
                            f"p_{letter}": rho[j,j].real})
        reading["predicted_Q_B"] = forecast
        reading["B_error"] = reading["Q_B"]-forecast
        rows.append(reading)
        for i, a in enumerate("SAB"):
            for j, b in enumerate("SAB"):
                matrices.append(dict(route=route, row=a, col=b, real=d[i,j].real,
                                     imag=d[i,j].imag, sparse_real=d2[i,j].real,
                                     sparse_imag=d2[i,j].imag))
        test(primary, route, "A_residual", abs(reading["Q_A"]-TARGET), "<=", 1e-9)
        test(primary, route, "mass", m, ">=", .05)
        test(controls, route, "full_vector_max_error", max(abs(psi_2-psi)), "<=", 1e-9)
        test(controls, route, "deposited_matrix_max_error", np.max(abs(d-d2)), "<=", 1e-9)
        test(controls, route, "norm_squared_error", abs(np.vdot(psi,psi).real-1), "<=", 1e-9)
        test(controls, route, "minimum_matrix_eigenvalue", np.linalg.eigvalsh(d).min(), ">=", -1e-10)
        test(controls, route, "conditional_trace_error", abs(rho.trace()-1), "<=", 1e-9)
    test(primary, "pair", "B_gap", abs(rows[0]["Q_B"]-rows[1]["Q_B"]), ">", .02)
    test(primary, "pair", "max_B_forecast_error", max(abs(r["B_error"]) for r in rows), ">", .01)
    blank_u, blank_l = "."*len(routes[0]["upper"]), "."*len(routes[0]["lower"])
    v1 = float(routes[0]["v"])
    _, empty = sector(blank_u, blank_l, v1)
    d = empty.T @ empty.conj()
    m = d.trace().real
    rho = d/m
    test(controls, "blank", "mass", m, ">=", .01)
    for j,name in ((1,"A"), (2,"B")):
        test(controls, "blank", f"max_abs_Q_X_p_{name}", max(abs(-2*rho[j,0].imag),
             abs(2*rho[j,0].real), abs(rho[j,j].real)), "<", 1e-9)
    _, detached = sector(blank_u,blank_l,v1,connected=False)
    test(controls, "detached", "mass", np.vdot(detached,detached).real, "<", 1e-12)
    with (lock.parent/"calibration.csv").open() as src:
        for c in csv.DictReader(src):
            tag = f'rest_{c["probe"]}_{c["u"]}'
            test(controls, tag, "Q_fit_error", abs(float(c["rest_fit_residual"])), "<=", 1e-9)
            if float(c["u"]) > 0:
                test(controls, tag, "positive_Q", float(c["Q"]), ">", 0.)
    for name, data in (("readings",rows),("density",matrices),("checks",controls),("primary",primary)):
        save(out/f"{name}.csv",list(data[0]),data)
    draw(rows,out)
    if not all(c["passed"] for c in controls):
        raise RuntimeError("A numerical or apparatus control failed")
    print("Frozen primary criteria:", sum(c["passed"] for c in primary), "of", len(primary))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    sub.add_parser("select").add_argument("--out", type=Path, required=True)
    scoring = sub.add_parser("score")
    scoring.add_argument("--lock", type=Path, required=True)
    scoring.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    if args.mode == "select":
        select(args.out)
    else:
        score(args.lock, args.out)
