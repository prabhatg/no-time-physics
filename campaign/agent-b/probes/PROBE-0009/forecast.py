"""Agent B · PROBE-0009 · frozen forecast rules.  Reads the public commissioning records only.

Usage: python3 forecast.py COMMISSIONING.json FORECASTS.json

Twelve coordinates per issued preparation of the held cohort: the frequency and the signed spin sum of each of the six
three-record cells that an ordered route can reach with all three pointers read.  Three rules:
  candidate            three linked records: state weights by maximum likelihood on the linked commissioning cohort
  separate_second      rival: the three single-pointer cohorts only, exchange taken as independent of route
  last_two_records     rival: the candidate's frequencies, spin set by the fifth and sixth records alone
Each rule carries its own covariance: a 400-draw parametric bootstrap of every commissioning count and of the gradient
standard, plus the multinomial sampling covariance of the held cohort at its issued size.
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
N_HELD, N_CONTROL, DRAWS, GRADIENT_SD, SEED = 200_000, 30_000, 400, 0.003, 90009
IDEAL = {s: ("early" if s.endswith("swapped") else "late", "late" if s[0] == "A" else "early", "early" if s[0] == "C" else "late") for s in STATES}
MAIN = ["%s_%s_%s" % IDEAL[s] for s in STATES]          # the cell each state lands in when all three pointers read true
LABELS = ["p_" + c for c in MAIN] + ["spin_" + c for c in MAIN]
CELLS = ["%s_%s_%s" % (a, b, c) for a in T for b in T for c in T]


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


J = {h: np.array([bessel(s, h) for s in STATES]) for h in (1, 2)}
DJ = {h: (np.array([bessel(s, h, 1 + GRADIENT_SD) for s in STATES]) - np.array([bessel(s, h, 1 - GRADIENT_SD) for s in STATES])) / (2 * GRADIENT_SD) for h in (1, 2)}


def pooled(com, pointer):
    """Counts (early, late, missing) of one pointer for each ideal bin, pooled over the pure orders with that bin."""
    out = {"early": np.zeros(3), "late": np.zeros(3)}
    for row in com["pointer_calibration"][pointer].values():
        out[row["ideal"]] += [row[t] for t in T]
    return out


def counts(com):
    return {"cal": {p: pooled(com, p) for p in POINTERS},
            "single": {p: np.array([com["source_%s_only" % p][t] for t in T], float) for p in POINTERS},
            "linked": np.array([com["source_linked"]["cells"][c] for c in CELLS], float),
            "analyzer": np.array([com["analyzer_coil_off_x_with_pointers"][k] for k in ("plus", "minus", "missing")], float)}


def model_vectors(k, gradient_scale=1.0):
    """All three rules' 12-vectors and control forecasts from one set of commissioning counts."""
    R = {p: {b: k["cal"][p][b] / k["cal"][p][b].sum() for b in ("early", "late")} for p in POINTERS}
    cell_given = np.array([[R["second"][IDEAL[s][0]][a] * R["fifth"][IDEAL[s][1]][b] * R["sixth"][IDEAL[s][2]][c]
                            for a in range(3) for b in range(3) for c in range(3)] for s in STATES])            # 6 x 27
    pi = np.full(6, 1 / 6)                                                                                      # maximum likelihood by EM
    for _ in range(200):
        post = pi[:, None] * cell_given
        post /= post.sum(axis=0, keepdims=True)
        pi = (post * k["linked"][None, :]).sum(axis=1) / k["linked"].sum()
    frac = lambda p, i: k["single"][p][i] / k["single"][p].sum()
    solve = lambda p, target: (target - R[p]["early"][1]) / (R[p]["late"][1] - R[p]["early"][1])                # fraction whose ideal bin is late
    wa, wab, unswapped = solve("fifth", frac("fifth", 1)), solve("sixth", frac("sixth", 1)), solve("second", frac("second", 1))
    w = np.array([wa, wab - wa, 1 - wab])
    pi_sep = np.array([w[i // 2] * (unswapped if i % 2 == 0 else 1 - unswapped) for i in range(6)])
    scale = (k["analyzer"][0] - k["analyzer"][1]) / k["analyzer"].sum()
    eta = 1 - k["analyzer"][2] / k["analyzer"].sum()
    x = scale * (J[1] + DJ[1] * (gradient_scale - 1))
    x2 = scale * (J[2] + DJ[2] * (gradient_scale - 1))
    main = [CELLS.index(c) for c in MAIN]
    A = cell_given[:, main]                                                                                     # 6 states x 6 main cells
    pair = lambda v, wts: np.repeat([(wts[2 * r] * v[2 * r] + wts[2 * r + 1] * v[2 * r + 1]) / (wts[2 * r] + wts[2 * r + 1]) for r in range(3)], 2)
    vec = lambda wts, xs: np.concatenate([wts @ A, (wts * xs) @ A])
    return {"candidate": vec(pi, x), "separate_second": vec(pi_sep, x), "last_two_records": vec(pi, pair(x, pi))}, \
           {"coil_off_x": scale, "second_harmonic_x": float(pi @ x2)}, {"state_weights": pi, "separate_weights": pi_sep, "spin_scale": scale, "spin_detected": eta}


def sampling_cov(v, eta, n):
    f, s = v[:6], v[6:]
    C = np.zeros((12, 12))
    C[:6, :6] = (np.diag(f) - np.outer(f, f)) / n
    C[6:, 6:] = (np.diag(f * eta) - np.outer(s, s)) / n
    C[:6, 6:] = (np.diag(s) - np.outer(f, s)) / n
    C[6:, :6] = C[:6, 6:].T
    return C


def main(com_path, out_path):
    com = json.load(open(com_path))
    k = counts(com)
    vecs, ctl, info = model_vectors(k)
    rng = np.random.default_rng(SEED)
    boot = {m: [] for m in vecs}
    bctl = {c: [] for c in ctl}
    for _ in range(DRAWS):
        kb = {"cal": {p: {b: rng.multinomial(int(k["cal"][p][b].sum()), k["cal"][p][b] / k["cal"][p][b].sum()).astype(float) for b in ("early", "late")} for p in POINTERS},
              "single": {p: rng.multinomial(int(k["single"][p].sum()), k["single"][p] / k["single"][p].sum()).astype(float) for p in POINTERS},
              "linked": rng.multinomial(int(k["linked"].sum()), k["linked"] / k["linked"].sum()).astype(float),
              "analyzer": rng.multinomial(int(k["analyzer"].sum()), k["analyzer"] / k["analyzer"].sum()).astype(float)}
        v, c, _i = model_vectors(kb, 1 + GRADIENT_SD * rng.standard_normal())
        for m in vecs:
            boot[m].append(v[m])
        for c_ in ctl:
            bctl[c_].append(c[c_])
    out = {"lane": "PROBE-0009", "agent": "B", "kind": "frozen forecasts from public commissioning records", "labels": LABELS, "issued": N_HELD,
           "states": STATES, "main_cells": MAIN, "bessel_fundamental": dict(zip(STATES, J[1].tolist())), "bessel_second_harmonic": dict(zip(STATES, J[2].tolist())),
           "state_weights_candidate": dict(zip(STATES, info["state_weights"].tolist())), "state_weights_separate_second": dict(zip(STATES, info["separate_weights"].tolist())),
           "spin_scale": float(info["spin_scale"]), "models": {}, "controls": {}}
    for m, v in vecs.items():
        cal = np.cov(np.array(boot[m]).T, ddof=1)
        out["models"][m] = {"mean": v.tolist(), "cov": (cal + sampling_cov(v, info["spin_detected"], N_HELD)).tolist(), "calibration_cov": cal.tolist()}
    for c_, v in ctl.items():
        out["controls"][c_] = {"mean": float(v), "sd": float(math.sqrt(np.var(bctl[c_], ddof=1) + (info["spin_detected"] - v ** 2) / N_CONTROL))}
    json.dump(out, open(out_path, "w"), indent=1)
    open(out_path, "a").write("\n")


if __name__ == "__main__":
    main(*sys.argv[1:3])
