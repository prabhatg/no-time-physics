"""Agent B · PROBE-0012 · frozen forecast rules.  Reads the public commissioning records only.

Usage: python3 forecast.py COMMISSIONING.json FORECASTS.json

Sixteen coordinates, each per issued preparation of its held pair cohort: the frequency and the signed spin sum of the
four cells in which both pointers of the pair read, for the (second, fifth) cohort and for the (second, sixth) cohort.
Three rules:
  candidate        both pair cohorts together: six state weights by maximum likelihood on the two commissioning pair
                   tables jointly, then the supplied flight law
  own_pair         rival: each held cohort is forecast from its own commissioning pair table; the two routes its pair
                   cannot tell apart are split by the single-pointer cohorts, the same way for both orders
  ignores_second   rival: the candidate's weights, spin set by the route alone (both orders of a route share one value)
Each rule carries its own covariance: a 1,600-draw parametric bootstrap of every commissioning count and of the gradient
standard, plus the multinomial sampling covariance of each held cohort at its issued size.
"""
import json, math, sys
import numpy as np
from scipy.integrate import quad
from scipy.special import j0

G0, H, GYRO, GRAD = 9.80665, 0.060, 1.83247e8, 0.76077e-6
P = math.sqrt(8 * H / G0)
L, S = 1.12, 0.88
ROUTE = {"A": (1, L, S, L, L, S, S, 1), "B": (1, L, S, L, S, L, S, 1), "C": (1, L, S, L, S, S, L, 1)}
STATES = [k + s for k in "ABC" for s in ("", "-swapped")]
POINTERS, T = ("second", "fifth", "sixth"), ("early", "late", "missing")
PAIRS = {"25": ("second", "fifth"), "26": ("second", "sixth")}
N_HELD, N_CONTROL, DRAWS, GRADIENT_SD, SEED = 400_000, 30_000, 1600, 0.003, 90012
IDEAL = {s: {"second": "early" if s.endswith("swapped") else "late", "fifth": "late" if s[0] == "A" else "early", "sixth": "early" if s[0] == "C" else "late"} for s in STATES}
CELLS = ["%s_%s" % (a, b) for a in T for b in T]
MAIN = ["%s_%s" % (a, b) for a in T[:2] for b in T[:2]]                       # both pointers of the pair read
LABELS = ["p%s_%s" % (k, c) for k in PAIRS for c in MAIN] + ["spin%s_%s" % (k, c) for k in PAIRS for c in MAIN]


def order(state):
    m = ROUTE[state[0]]
    return (m[0], m[2], m[1]) + m[3:] if state.endswith("swapped") else m


def bessel(state, harmonic, gradient_scale=1.0):
    w = math.tau * harmonic / P
    re = im = t0 = 0.0
    for m in order(state):
        D = P * m
        re += quad(lambda s: G0 * s * (D - s) / 2 * math.cos(w * (t0 + s)), 0, D, epsabs=1e-15, epsrel=1e-13, limit=200)[0]
        im += quad(lambda s: G0 * s * (D - s) / 2 * math.sin(w * (t0 + s)), 0, D, epsabs=1e-15, epsrel=1e-13, limit=200)[0]
        t0 += D
    return float(j0(GYRO * GRAD * gradient_scale * math.hypot(re, im)))


J = np.array([bessel(s, 1) for s in STATES])
DJ = (np.array([bessel(s, 1, 1 + GRADIENT_SD) for s in STATES]) - np.array([bessel(s, 1, 1 - GRADIENT_SD) for s in STATES])) / (2 * GRADIENT_SD)


def pooled(com, pointer):
    """Counts (early, late, missing) of one pointer for each ideal bin, pooled over the pure orders with that bin."""
    out = {"early": np.zeros(3), "late": np.zeros(3)}
    for row in com["pointer_calibration"][pointer].values():
        out[row["ideal"]] += [row[t] for t in T]
    return out


def counts(com):
    return {"cal": {p: pooled(com, p) for p in POINTERS},
            "single": {p: np.array([com["source_%s_only" % p][t] for t in T], float) for p in POINTERS},
            "pair": {k: np.array([com["source_pair_" + k]["cells"][c] for c in CELLS], float) for k in PAIRS},
            "analyzer": {k: np.array([com["analyzer_coil_off_x_pair_" + k][x] for x in ("plus", "minus", "missing")], float) for k in PAIRS}}


def em(cell_given, table, start, iterations=400):
    """Maximum-likelihood weights of the rows of cell_given (states x cells) for one or more count tables."""
    pi = np.array(start, float)
    for _ in range(iterations):
        acc = np.zeros(len(pi))
        for g, n in zip(cell_given, table):
            post = pi[:, None] * g
            post /= post.sum(axis=0, keepdims=True)
            acc += (post * n[None, :]).sum(axis=1)
        pi = acc / sum(n.sum() for n in table)
    return pi


def model_vectors(k, gradient_scale=1.0, start=None):
    """All three rules' 16-vectors and the two control forecasts from one set of commissioning counts.
    start = (six weights, four (second, fifth) weights, four (second, sixth) weights) warm-starts the three fits, as
    the bootstrap does from the point estimate; 150 iterations from there move a weight by less than 1e-6."""
    s6, s25, s26, its = (np.full(6, 1 / 6), np.full(4, 1 / 4), np.full(4, 1 / 4), 400) if start is None else (*start, 150)
    R = {p: {b: k["cal"][p][b] / k["cal"][p][b].sum() for b in ("early", "late")} for p in POINTERS}
    given = {key: np.array([[R[pair[0]][IDEAL[s][pair[0]]][a] * R[pair[1]][IDEAL[s][pair[1]]][b] for a in range(3) for b in range(3)] for s in STATES])
             for key, pair in PAIRS.items()}                                                                    # 6 states x 9 cells, per pair
    pi = em([given["25"], given["26"]], [k["pair"]["25"], k["pair"]["26"]], s6, its)                            # candidate: both tables jointly
    frac = lambda p, i: k["single"][p][i] / k["single"][p].sum()
    solve = lambda p, target: (target - R[p]["early"][1]) / (R[p]["late"][1] - R[p]["early"][1])                # fraction whose ideal bin is late
    wa, wab = solve("fifth", frac("fifth", 1)), solve("sixth", frac("sixth", 1))                                # P(A), P(A or B) from the single-pointer cohorts
    # own-pair rival.  The (second, fifth) table fixes (A, not A) x (order); the (second, sixth) table fixes (C, not C) x (order).
    merged25 = np.array([given["25"][0], given["25"][1], given["25"][2], given["25"][3]])                        # A, A-swapped, not-A, not-A-swapped (B rows equal C rows)
    q25 = em([merged25], [k["pair"]["25"]], s25, its)
    fc = (1 - wab) / (1 - wa)                                                                                   # share of C among not-A, taken as the same for both orders
    own25 = np.array([q25[0], q25[1], q25[2] * (1 - fc), q25[3] * (1 - fc), q25[2] * fc, q25[3] * fc])
    merged26 = np.array([given["26"][0], given["26"][1], given["26"][4], given["26"][5]])                        # not-C, not-C-swapped, C, C-swapped (A rows equal B rows)
    q26 = em([merged26], [k["pair"]["26"]], s26, its)
    fa = wa / wab                                                                                               # share of A among not-C, taken as the same for both orders
    own26 = np.array([q26[0] * fa, q26[1] * fa, q26[0] * (1 - fa), q26[1] * (1 - fa), q26[2], q26[3]])
    scale = {key: (k["analyzer"][key][0] - k["analyzer"][key][1]) / k["analyzer"][key].sum() for key in PAIRS}
    eta = {key: 1 - k["analyzer"][key][2] / k["analyzer"][key].sum() for key in PAIRS}
    bess = J + DJ * (gradient_scale - 1)
    main = [CELLS.index(c) for c in MAIN]
    route_only = lambda v, w: np.repeat([(w[2 * r] * v[2 * r] + w[2 * r + 1] * v[2 * r + 1]) / (w[2 * r] + w[2 * r + 1]) for r in range(3)], 2)

    def vec(w25, w26, spin_of):
        f = [w @ given[key][:, main] for key, w in (("25", w25), ("26", w26))]
        s = [(w * scale[key] * spin_of(w)) @ given[key][:, main] for key, w in (("25", w25), ("26", w26))]
        return np.concatenate(f + s)

    return {"candidate": vec(pi, pi, lambda w: bess), "own_pair": vec(own25, own26, lambda w: bess), "ignores_second": vec(pi, pi, lambda w: route_only(bess, w))}, \
           {"coil_off_x_pair_" + key: scale[key] for key in PAIRS}, \
           {"state_weights": pi, "own_pair_weights_25": own25, "own_pair_weights_26": own26, "spin_scale": scale, "spin_detected": eta, "start": (pi, q25, q26)}


def sampling_cov(v, eta, n):
    """Multinomial covariance of (frequencies, spin sums) per issued preparation; the two held cohorts are independent."""
    C = np.zeros((16, 16))
    for i, key in enumerate(PAIRS):
        fi, si = slice(4 * i, 4 * i + 4), slice(8 + 4 * i, 8 + 4 * i + 4)
        f, s = v[fi], v[si]
        C[fi, fi] = (np.diag(f) - np.outer(f, f)) / n
        C[si, si] = (np.diag(f * eta[key]) - np.outer(s, s)) / n
        C[fi, si] = (np.diag(s) - np.outer(f, s)) / n
        C[si, fi] = C[fi, si].T
    return C


def main(com_path, out_path):
    com = json.load(open(com_path))
    k = counts(com)
    vecs, ctl, info = model_vectors(k)
    rng = np.random.default_rng(SEED)
    boot, bctl = {m: [] for m in vecs}, {c: [] for c in ctl}
    multi = lambda n: rng.multinomial(int(n.sum()), n / n.sum()).astype(float)
    for _ in range(DRAWS):
        kb = {"cal": {p: {b: multi(k["cal"][p][b]) for b in ("early", "late")} for p in POINTERS}, "single": {p: multi(k["single"][p]) for p in POINTERS},
              "pair": {key: multi(k["pair"][key]) for key in PAIRS}, "analyzer": {key: multi(k["analyzer"][key]) for key in PAIRS}}
        v, c, _i = model_vectors(kb, 1 + GRADIENT_SD * rng.standard_normal(), info["start"])
        for m in vecs:
            boot[m].append(v[m])
        for c_ in ctl:
            bctl[c_].append(c[c_])
    out = {"lane": "PROBE-0012", "agent": "B", "kind": "frozen forecasts from public commissioning records", "labels": LABELS, "issued_per_pair_cohort": N_HELD,
           "pairs": {key: list(p) for key, p in PAIRS.items()}, "states": STATES, "main_cells": MAIN, "bessel_fundamental": dict(zip(STATES, J.tolist())),
           "state_weights_candidate": dict(zip(STATES, info["state_weights"].tolist())),
           "state_weights_own_pair": {key: dict(zip(STATES, info["own_pair_weights_" + key].tolist())) for key in PAIRS},
           "spin_scale": {key: float(v) for key, v in info["spin_scale"].items()}, "models": {}, "controls": {}}
    for m, v in vecs.items():
        cal = np.cov(np.array(boot[m]).T, ddof=1)
        out["models"][m] = {"mean": v.tolist(), "cov": (cal + sampling_cov(v, info["spin_detected"], N_HELD)).tolist(), "calibration_cov": cal.tolist()}
    for c_, v in ctl.items():
        key = c_[-2:]
        out["controls"][c_] = {"mean": float(v), "sd": float(math.sqrt(np.var(bctl[c_], ddof=1) + (info["spin_detected"][key] - v ** 2) / N_CONTROL))}
    json.dump(out, open(out_path, "w"), indent=1)
    open(out_path, "a").write("\n")


if __name__ == "__main__":
    main(*sys.argv[1:3])
