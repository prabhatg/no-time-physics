"""Finite carrier on a two-arm graph; ordered basis (position, internal excitation)."""
import csv
from pathlib import Path

import numpy as np
from scipy.linalg import block_diag, eigh, expm, solve_continuous_lyapunov

ROOT = Path(__file__).resolve().parent
CASES = {"blank": ("..", ".."), "A_only": ("A.", "A."),
         "reference": ("AB", "BA"), "long_lower": ("AB", "B.A"),
         "swap": ("BA", "A.B"), "repeat": ("ABA", "B.A")}
COUPLINGS = {"A": (1, 2/3), "B": (2, 1.)}
KAPPA = 1.


def graph(arms):
    labels, edges = [".", "."], []
    for arm in arms:
        left = 0
        for label in arm:
            right = len(labels)
            labels.append(label)
            edges.append((left, right))
            left = right
        edges.append((left, 1))
    return labels, edges


def balance(arms):
    labels, edges = graph(arms)
    adjacency = np.zeros((len(labels), len(labels)))
    for left, right in edges:
        adjacency[left, right] = adjacency[right, left] = -1
    contacts = []
    for label in labels:
        exchange = np.zeros((3, 3))
        if label in COUPLINGS:
            j, g = COUPLINGS[label]
            exchange[0, j] = exchange[j, 0] = g
        contacts.append(exchange)
    h = np.kron(adjacency, np.eye(3)) + block_diag(*contacts)
    port = np.eye(len(h))[3:6]
    energies, vectors = eigh(h)
    # For each degenerate eigenspace retain only directions visible to the port.
    bright = []
    for group in np.split(np.arange(len(h)), np.flatnonzero(np.diff(energies) > 1e-10) + 1):
        space = vectors[:, group]
        _, singular, vh = np.linalg.svd(port @ space, full_matrices=False)
        bright.append(space @ vh[singular > 1e-10].T)
    basis = np.column_stack(bright)
    launch = basis[0]
    detector = port @ basis
    generator = -1j * basis.T @ h @ basis - KAPPA * detector.T @ detector / 2
    assert np.max(np.linalg.eigvals(generator).real) < -1e-10
    integrated = solve_continuous_lyapunov(generator, -np.outer(launch, launch))
    return KAPPA * detector @ integrated @ detector.T, 1 - launch @ launch


def external_clock(arms):
    # Assemble every hopping and exchange matrix element in the full position basis.
    labels, edges = graph(arms)
    n = 3 * len(labels)
    gen = np.zeros((n, n), complex)
    for left, right in edges:
        for j in range(3):
            p, q = 3*left+j, 3*right+j
            gen[p, q] = gen[q, p] = 1j
    for k, label in enumerate(labels):
        if label in COUPLINGS:
            j, strength = COUPLINGS[label]
            gen[3*k, 3*k+j] = gen[3*k+j, 3*k] = -1j * strength
    for k in range(3, 6):
        gen[k, k] -= KAPPA/2
    # Integrate conventional jump probabilities over [0,1] by Gauss quadrature.
    # Then compose adjacent time intervals until the full bright mass is exhausted.
    effect = np.zeros((3, 3, n, n), complex)
    nodes, weights = np.polynomial.legendre.leggauss(16)
    for node, weight in zip(nodes, weights):
        rows = expm(gen * ((node+1)/2))[3:6]
        effect += (KAPPA*weight/2) * np.einsum("ia,jb->ijba", rows, rows.conj())
    step = expm(gen)
    samples = {}
    for k in range(17):
        t = 2**k
        if t in (2, 8, 32, 65536):
            samples[t] = effect[:, :, 0, 0].copy(), np.linalg.norm(step[:, 0])**2
        if t < 65536:
            effect += step.conj().T @ effect @ step
            step = step @ step
    return samples


def readings(matrix):
    mass = np.trace(matrix).real
    rho = matrix / mass
    return [mass, rho[1, 1].real, rho[2, 2].real, -2*rho[1, 0].imag, -2*rho[2, 0].imag]


def table(name, columns, rows):
    with (ROOT / name).open("w", newline="") as out:
        write = csv.writer(out, lineterminator="\n")
        write.writerow(columns.split())
        for row in rows:
            write.writerow([f"{v:.12g}" if isinstance(v, (float, np.floating)) else v for v in row])


def main():
    totals, matrices, windows, checks = [], [], [], []
    read = {}
    def check(case, name, value, relation, limit):
        ok = value < limit if relation == "<" else value > limit
        checks.append([case, name, value, relation, limit, int(ok)])
    for case, arms in CASES.items():
        mat, dark = balance(arms)
        external = external_clock(arms)
        final, survival = external[65536]
        r = readings(mat)
        read[case] = np.array(r)
        marked = mat.copy()
        marked[0, 1:] = marked[1:, 0] = 0
        marked_r = readings(marked)
        totals.append([case, *arms, *r, dark, *marked_r[1:]])
        for i in range(3):
            for j in range(3):
                matrices.append([case, i, j, mat[i,j].real, mat[i,j].imag, final[i,j].real, final[i,j].imag])
        if case == "long_lower":
            for t, (window, remaining) in external.items():
                windows.append([t, *readings(window), remaining])
        check(case, "benchmark_matrix", np.max(np.abs(final-mat)), "<", 1e-7)
        check(case, "benchmark_survival", abs(survival-dark), "<", 1e-7)
        check(case, "normalization", abs(r[0]+dark-1), "<", 1e-9)
        check(case, "hermiticity", np.max(np.abs(mat-mat.conj().T)), "<", 1e-9)
        check(case, "min_eigenvalue", np.linalg.eigvalsh(mat).min(), ">", -1e-9)
        check(case, "marker_pop_error", max(abs(np.array(r[:3])-marked_r[:3])), "<", 1e-10)
        check(case, "marker_quadratures", max(abs(np.array(marked_r[3:]))), "<", 1e-10)
    check("blank", "excitation_or_phase", max(abs(read["blank"][1:])), "<", 1e-9)
    check("A_only", "A_population", read["A_only"][1], ">", .02)
    check("A_only", "B_response", max(abs(read["A_only"][[2,4]])), "<", 1e-9)
    for j, index in [("A",3), ("B",4)]:
        check("long_lower", j+"_abs_Q", abs(read["long_lower"][index]), ">", .02)
    held = np.stack([read[k][3:] for k in ("long_lower","swap","repeat")])
    check("held_out", "largest_geometry_shift", np.max(abs(held-read["reference"][3:])), ">", .02)
    check("held_out", "largest_marked_difference", np.max(abs(held)), ">", .02)
    cols = "mass p_A p_B Q_A Q_B"
    table("readings.csv", "case upper lower "+cols+" dark marked_p_A marked_p_B marked_Q_A marked_Q_B", totals)
    table("density.csv", "case row col balance_real balance_imag timed_real timed_imag", matrices)
    table("windows.csv", "time "+cols+" survival", windows)
    table("checks.csv","case test value relation limit pass", checks)
    print(f"{sum(c[-1] for c in checks)}/{len(checks)} checks passed")
    for c in checks:
        if not c[-1]:
            print("Frozen miss:", c)


if __name__ == "__main__":
    main()
