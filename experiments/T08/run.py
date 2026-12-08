"""Snapshot receiver occupancy in a closed graph, using the routes selected in T07."""
import argparse
import csv
import os
from pathlib import Path

# Small dense decompositions are fastest and most reproducible with one BLAS thread.
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

ROOT = Path(__file__).resolve().parent
LENGTHS = (8, 16, 32, 64)
GATES = (4, 8, 16, 24, 32, 48, 64)
EXCHANGE = {"A": (1, 2/3), "B": (2, 1.)}
PRIMARY = (32, 16)


def dense_model(upper, lower, v, length, connected=True):
    """Assemble a graph adjacency and local internal operators by tensor products."""
    labels = [".", ".", *upper, *lower]
    receiver_start = len(labels)
    n = receiver_start + length
    adjacency = np.zeros((n, n))
    first = 2
    for arm in (upper, lower):
        ordered = [0, *range(first, first + len(arm)), 1]
        for p, q in zip(ordered, ordered[1:]):
            adjacency[p, q] = adjacency[q, p] = -1.
        first += len(arm)
    adjacency[0, 2] = adjacency[2, 0] = -v
    if connected:
        adjacency[1, receiver_start] = adjacency[receiver_start, 1] = -1.
    for site in range(receiver_start, n-1):
        adjacency[site, site+1] = adjacency[site+1, site] = -1.
    hamiltonian = np.kron(adjacency, np.eye(3))
    for site, label in enumerate(labels):
        if label in EXCHANGE:
            probe, g = EXCHANGE[label]
            hamiltonian[3*site, 3*site+probe] = hamiltonian[3*site+probe, 3*site] = g
    return hamiltonian, receiver_start


def sparse_model(upper, lower, v, length):
    """Independently enumerate each spatial × internal basis transition."""
    rows, columns, values = [], [], []

    def couple(a, b, weight):
        rows.extend((a, b))
        columns.extend((b, a))
        values.extend((weight, weight))

    def hop(a, b, weight):
        for s in (0, 1, 2):
            couple(3*a+s, 3*b+s, weight)

    pos = 2
    for arm_idx, arm in enumerate([upper, lower]):
        previous = 0
        for k, label in enumerate(arm):
            hop(previous, pos, -v if arm_idx == 0 and k == 0 else -1.)
            if label == "A":
                couple(3*pos, 3*pos + 1, 2/3)
            elif label == "B":
                couple(3*pos, 3*pos + 2, 1.)
            previous, pos = pos, pos+1
        hop(previous, 1, -1.)
    previous = 1
    for _ in range(length):
        hop(previous, pos, -1.)
        previous, pos = pos, pos+1
    return coo_matrix((values, (rows, columns)), shape=(3*pos, 3*pos)).tocsr()


def record(psi, first):
    block = psi.reshape((-1, 3))[first:]
    deposited = block.T @ block.conj()
    mass = np.trace(deposited).real
    readings = {"mass": mass}
    rho = deposited / mass if mass > 1.e-12 else np.full((3, 3), complex(np.nan, np.nan))
    for j, name in ((1, "A"), (2, "B")):
        readings[f"p_{name}"] = rho[j, j].real
        readings[f"Q_{name}"] = -2*rho[j, 0].imag
        readings[f"X_{name}"] = 2*rho[j, 0].real
    return readings, deposited


def write_rows(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(x, ".14g") if isinstance(x, (float, np.floating))
                             else x for k, x in row.items()})


def plot(differences, output):
    # Plot signed differences; matched and separated bands can be read independently.
    matplotlib.rcParams.update({"svg.hashsalt": "T08", "svg.fonttype": "none", "font.size": 10})
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.7), sharex=True, layout="constrained")
    for ax, key, threshold, title in zip(axes, ("delta_A", "delta_B"), (.005, .020),
                                         ("Probe A · match tolerance ±0.005",
                                          "Probe B · split threshold ±0.020")):
        ax.axhspan(-threshold, threshold, color="0.90")
        for length, ls in zip(LENGTHS, ("--", "-.", "-", ":")):
            selected = [r for r in differences if r["L"] == length]
            ax.plot([r["gate"] for r in selected], [r[key] for r in selected],
                    linestyle=ls, marker=".", label=f"L={length}")
        primary = next(r for r in differences if (r["L"], r["gate"]) == PRIMARY)
        ax.scatter([16], [primary[key]], marker="o", facecolors="none", edgecolors="k",
                   s=90, zorder=8, label="Primary")
        ax.set(title=title, xlabel="External gate (ℏ/J)")
        ax.axhline(0, color="0.45", lw=.6)
    axes[0].set_ylabel("Signed phase difference R1 − R2")
    axes[1].legend(ncol=2, fontsize=8)
    fig.savefig(output / "receiver.svg", metadata={"Date": None})
    plt.close(fig)


def main(output):
    output.mkdir(parents=True, exist_ok=True)
    with (ROOT / "routes.csv").open() as src:
        routes = list(csv.DictReader(src))
    assert [r["route"] for r in routes] == ["R1", "R2"]
    totals, matrices, checks, lookup = [], [], [], {}

    def check(case, test, value, relation, limit):
        ok = value >= limit if relation == ">=" else value <= limit
        checks.append(dict(case=case, test=test, value=value, relation=relation,
                           limit=limit, passed=int(ok)))

    for row in routes:
        name, upper, lower = (row[k] for k in ("route", "upper", "lower"))
        v = float(row["v"])
        for length in LENGTHS:
            h, first = dense_model(upper, lower, v, length)
            e, u = eigh(h)
            for gate in GATES:
                psi = u @ (np.exp(-1j * e * gate) * u[0].conj())
                readings, d = record(psi, first)
                totals.append(dict(route=name, L=length, gate=gate, **readings))
                lookup[name, length, gate] = readings
                for i, a in enumerate("SAB"):
                    for j, b in enumerate("SAB"):
                        matrices.append(dict(route=name, L=length, gate=gate, row=a, col=b,
                                             real=d[i, j].real, imag=d[i, j].imag))
                tag = f"{name}_L{length}_t{gate}"
                check(tag, "total_norm_error", abs(np.vdot(psi, psi).real-1.), "<=", 1e-9)
                check(tag, "min_receiver_eigenvalue", np.linalg.eigvalsh(d).min(), ">=", -1e-10)
                if (length, gate) == PRIMARY:
                    hs = sparse_model(upper, lower, v, length)
                    launch = np.zeros(len(h), complex)
                    launch[0] = 1
                    by_exponential = expm_multiply((-1j*gate)*hs, launch, traceA=0.)
                    reversed_psi = expm_multiply((1j*gate)*hs, psi, traceA=0.)
                    check(tag, "sparse_dense_max_error", np.max(abs(psi-by_exponential)), "<=", 1e-9)
                    check(tag, "roundtrip_vector_error", np.linalg.norm(reversed_psi-launch), "<=", 1e-9)
    differences = []
    for length in LENGTHS:
        for gate in GATES:
            a, b = (lookup[n, length, gate] for n in ("R1", "R2"))
            da, db = (a[k] - b[k] for k in ("Q_A", "Q_B"))
            abundance = min(a["mass"], b["mass"])
            flags = [abundance >= .05, abs(da) <= .005, abs(db) >= .020]
            differences.append(dict(L=length, gate=gate, delta_A=da, delta_B=db,
                                    min_mass=abundance, mass_pass=int(flags[0]),
                                    A_match=int(flags[1]), B_split=int(flags[2]),
                                    joint_pass=int(all(flags))))
    for connected in (True, False):
        r = routes[0]
        h, first = dense_model("."*len(r["upper"]), "."*len(r["lower"]), float(r["v"]),
                               PRIMARY[0], connected)
        e, u = eigh(h)
        psi = u @ (np.exp(-1j*e*PRIMARY[1]) * u[0].conj())
        readings, d = record(psi, first)
        if connected:
            check("blank", "chain_population", readings["mass"], ">=", .01)
            check("blank", "unwanted_conditional_probe_population",
                  readings["p_A"]+readings["p_B"], "<=", 1e-10)
        else:
            check("detached", "chain_population", readings["mass"], "<=", 1e-12)
    write_rows(output/"readings.csv", totals)
    write_rows(output/"matrices.csv", matrices)
    write_rows(output/"differences.csv", differences)
    write_rows(output/"controls.csv", checks)
    plot(differences, output)
    if not all(row["passed"] for row in checks):
        raise RuntimeError("A numerical or control check failed; see controls.csv")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
