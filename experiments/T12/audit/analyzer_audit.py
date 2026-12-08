"""Independent T12 audit of the published selection and both analyzer readouts.

Run: python analyzer_audit.py --input /path/to/T12 --out /path/to/output
Inputs are the frozen T12 CSVs. This audit writes only its own CSV tables.
"""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.special import jv


def table(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, rows[0], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(v, ".15g") if isinstance(v, (float, np.floating)) else v
                             for k, v in row.items()})


def propagate(upper, lower, v, order=120):
    # Internal-major indexing with both junctions after the arms and chain.
    chain_start = len(upper) + len(lower)
    chain = list(range(chain_start, chain_start + 32))
    port, launch = chain[-1] + 1, chain[-1] + 2
    n = launch + 1
    transition = []
    spatial = []
    for offset, word, first in [(0, upper, v), (len(upper), lower, 1.0)]:
        positions = [launch, *range(offset, offset + len(word)), port]
        for i, (a, b) in enumerate(zip(positions, positions[1:])):
            spatial.append((a, b, -first if i == 0 else -1.0))
        for k, mark in enumerate(word):
            if mark in ("A", "B"):
                j, g = (1, 2/3) if mark == "A" else (2, 1.0)
                p = offset + k
                transition.append((p, p + j*n, g))
    spatial += [(left, right, -1.0) for left, right in zip([port] + chain[:-1], chain)]
    for a, b, c in spatial:
        for j in range(3):
            transition.append((a+j*n, b+j*n, c))
    row, col, val = zip(*transition)
    h = coo_matrix((val+val, (row+col, col+row)), shape=(3*n, 3*n)).tocsr()
    scale = float(np.max(abs(h).sum(axis=1)))
    scaled = h / scale
    t0 = np.zeros(3*n)
    t0[launch] = 1
    t1 = scaled @ t0
    arg = 16 * scale
    state = jv(0, arg)*t0 - 2j*jv(1, arg)*t1
    for k in range(2, order+1):
        t0, t1 = t1, 2*(scaled@t1) - t0
        state += 2*(-1j)**k*jv(k, arg)*t1
    return state, state.reshape(3, n)[:, chain]


def analyzer(chain, which):
    mass = np.sum(abs(chain)**2)
    src, probe = chain[[0, which]]
    spectator = chain[3-which]
    return np.array([np.vdot(x, x).real / mass for x in
                     ((src+1j*probe)/np.sqrt(2), (src-1j*probe)/np.sqrt(2), spectator)])


def run(root, out):
    out.mkdir(parents=True, exist_ok=True)
    check = []
    def compare(name, val, bound):
        check.append(dict(test=name, value=val, upper_bound=bound, passed=int(val<bound)))
    select = table(root/"selection_A_only.csv")
    max_a, max_m = 0., 0.
    for row in select:
        _, chain = propagate(row["upper"], row["lower"], float(row["v"]))
        probs = analyzer(chain, 1)
        max_a = max(max_a, abs(probs[0] - probs[1] - float(row["Q_A"])))
        max_m = max(max_m, abs(np.sum(abs(chain)**2)-float(row["mass"])))
    compare("one_quantum_analyzer_A_all_search_states", max_a, 1e-10)
    compare("chain_acceptance_all_search_states", max_m, 1e-10)
    truth = table(root/"readings.csv")
    matrices = table(root/"density.csv")
    locks = table(root/"locked.csv")
    calibrations = table(root/"calibration.csv")
    max_rest = 0.
    for row in calibrations:
        u = float(row["u"])
        g = 2/3 if row["probe"]=="A" else 1.0
        src, probe = np.cos(g*u), -1j*np.sin(g*u)
        a_plus = abs(src+1j*probe)**2 / 2
        a_minus = abs(src-1j*probe)**2 / 2
        max_rest = max(max_rest, abs(a_plus-a_minus-float(row["Q"])),
                       abs(abs(probe)**2-float(row["population"])))
    compare("separate_rest_population_and_signed_phase", max_rest, 1e-12)
    outputs = []
    common = float(np.sin(1.5*np.arcsin(0.2)))
    for lock, row in zip(locks, truth):
        args = (lock["upper"], lock["lower"], float(lock["v"]))
        full, chain = propagate(*args)
        extended, _ = propagate(*args, order=144)
        m = np.sum(abs(chain)**2)
        matrix = chain@chain.conj().T
        a = analyzer(chain,1)
        b = analyzer(chain,2)
        p_a = np.vdot(chain[1],chain[1]).real/m
        tag = lock["route"] + "_"
        compare(tag+"forecast_scalar_only", abs(common-float(row["predicted_Q_B"])), 1e-12)
        compare(tag+"order_sensitivity", np.max(abs(full-extended)), 1e-12)
        compare(tag+"normalization", abs(np.vdot(full,full).real-1), 1e-11)
        compare(tag+"probabilities", max(abs(sum(a)-1),abs(sum(b)-1)), 1e-12)
        compare(tag+"mass", abs(m-float(row["mass"])), 1e-11)
        compare(tag+"p_A", abs(p_a-float(row["p_A"])), 1e-11)
        compare(tag+"Q_A", abs(a[0]-a[1]-float(row["Q_A"])), 1e-11)
        compare(tag+"Q_B", abs(b[0]-b[1]-float(row["Q_B"])), 1e-11)
        error = 0.
        for entry in matrices:
            if entry["route"] != lock["route"]:
                continue
            i,j = ["SAB".index(entry[k]) for k in ("row","col")]
            error = max(error, abs(matrix[i,j]-complex(float(entry["real"]),float(entry["imag"]))))
        compare(tag+"unnormalized_3x3_matrix", error, 1e-11)
        outputs.append(dict(route=lock["route"], mass=m, A_plus=a[0], A_minus=a[1], A_zero=a[2],
                            p_A=p_a, Q_A=a[0]-a[1], B_plus=b[0], B_minus=b[1],
                            B_zero=b[2], Q_B=b[0]-b[1], forecast=common))
    write(out/"analyzer_probabilities.csv", outputs)
    write(out/"audit_checks.csv", check)
    print(f"Audited {len(select)} search states and two locked routes; {sum(r['passed'] for r in check)}/{len(check)} checks passed.")
    if not all(r["passed"] for r in check):
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.input,args.out)
