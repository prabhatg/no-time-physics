"""Agent B · PROBE-0014 · frozen forecast rules.  Reads the public commissioning records only.

Usage: python3 forecast.py COMMISSIONING.json FORECASTS.json

Sixteen coordinates, each per issued preparation of its held pair cohort: the frequency and the signed spin sum of the
four cells in which both pointers of the pair read, for the (second, fifth) cohort and for the (second, sixth) cohort.
Nine states: routes A, B, C times the order of flights 2 to 4 (unexchanged, x23, x34).  Four rules, a ladder by the
number of independent state weights their records fix:
  four_pairs    candidate, rank 9: nine weights by maximum likelihood on the four commissioning pair tables jointly
  three_pairs   rival, rank 8: the tables (second, fifth), (second, sixth), (third, fifth); the x34 share it cannot place
                between routes B and C is given to both in the same proportion
  third_alone   rival, rank 7: the tables (second, fifth), (second, sixth) and the third pointer on its own cohort; the
                x34 share is the same on every route
  three_route   rival, rank 6: the rule of T594, six states, no x34 order at all
Every rule then applies the supplied flight law to its own weights.  Each rule carries its own covariance: a 1,600-draw
parametric bootstrap of every commissioning count and of the gradient standard, plus the multinomial sampling
covariance of each held cohort at its issued size.
"""
import json, math, sys
import numpy as np
from scipy.integrate import quad
from scipy.special import j0

G0, H, GYRO, GRAD = 9.80665, 0.060, 1.83247e8, 0.76077e-6
P = math.sqrt(8 * H / G0)
L, S = 1.12, 0.88
TAIL = {"A": (L, S, S), "B": (S, L, S), "C": (S, S, L)}                       # flights 5 to 7
HEAD = {"": (L, S, L), "-x23": (S, L, L), "-x34": (L, L, S)}                  # flights 2 to 4
STATES = [k + o for k in "ABC" for o in HEAD]
SIX = [i for i, s in enumerate(STATES) if not s.endswith("x34")]              # the states of T594
POINTERS, T = ("second", "third", "fifth", "sixth"), ("early", "late", "missing")
PAIRS = {"25": ("second", "fifth"), "26": ("second", "sixth"), "35": ("third", "fifth"), "36": ("third", "sixth")}
HELD = ("25", "26")
N_HELD, N_CONTROL, DRAWS, GRADIENT_SD, SEED = 800_000, 30_000, 1600, 0.003, 90014
IDEAL = {s: {"second": "early" if s.endswith("x23") else "late", "third": "late" if s.endswith("x34") else "early",
             "fifth": "late" if s[0] == "A" else "early", "sixth": "early" if s[0] == "C" else "late"} for s in STATES}
CELLS = ["%s_%s" % (a, b) for a in T for b in T]
MAIN = ["%s_%s" % (a, b) for a in T[:2] for b in T[:2]]                       # both pointers of the pair read
MAIN_INDEX = [CELLS.index(c) for c in MAIN]
LABELS = ["p%s_%s" % (k, c) for k in HELD for c in MAIN] + ["spin%s_%s" % (k, c) for k in HELD for c in MAIN]
RULES = ("four_pairs", "three_pairs", "third_alone", "three_route")


def order(state):
    return (1,) + HEAD[state[1:]] + TAIL[state[0]] + (1,)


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
            "analyzer": {k: np.array([com["analyzer_coil_off_x_pair_" + k][x] for x in ("plus", "minus", "missing")], float) for k in HELD}}


def em(cell_given, table, start, iterations):
    """Maximum-likelihood weights of the rows of cell_given for count tables; the tables are stacked along the cell axis."""
    g, n = np.concatenate(cell_given, axis=1), np.concatenate(table)
    pi = np.array(start, float)
    for _ in range(iterations):
        post = pi[:, None] * g
        pi = (post * (n / np.maximum(post.sum(axis=0), 1e-300))[None, :]).sum(axis=1) / n.sum()
    return pi


BIN = {p: np.array([0 if IDEAL[s][p] == "early" else 1 for s in STATES]) for p in POINTERS}
FLOOR = 1e-4                                                                  # a warm start never holds a weight below this, so a fit can leave zero


def cell_given(R, pair):
    """P(cell | state) for one pair: 9 states x 9 cells, from each pointer's calibrated response for its ideal bin."""
    a = np.stack([R[pair[0]]["early"], R[pair[0]]["late"]])[BIN[pair[0]]]
    b = np.stack([R[pair[1]]["early"], R[pair[1]]["late"]])[BIN[pair[1]]]
    return (a[:, :, None] * b[:, None, :]).reshape(9, 9)


def model_vectors(k, gradient_scale=1.0, start=None, rivals=True):
    """All four rules' 16-vectors and the two control forecasts from one set of commissioning counts.
    start = (nine weights, nine weights, six weights) warm-starts the three fits, as the bootstrap does from the point
    estimate, each weight raised to at least FLOOR; 400 iterations from there agree with a cold fit to 3e-5 in every
    weight.  The point estimate runs 3,000 iterations from equal weights.  rivals=False fits the candidate only."""
    if start is None:
        s9, s8, s6, its = np.full(9, 1 / 9), np.full(9, 1 / 9), np.full(6, 1 / 6), 3000
    else:
        s9, s8, s6 = (np.maximum(x, FLOOR) / np.maximum(x, FLOOR).sum() for x in start)
        its = 400
    R = {p: {b: k["cal"][p][b] / k["cal"][p][b].sum() for b in ("early", "late")} for p in POINTERS}
    given = {key: cell_given(R, pair) for key, pair in PAIRS.items()}
    scale = {key: (k["analyzer"][key][0] - k["analyzer"][key][1]) / k["analyzer"][key].sum() for key in HELD}
    eta = {key: 1 - k["analyzer"][key][2] / k["analyzer"][key].sum() for key in HELD}
    bess = J + DJ * (gradient_scale - 1)

    def vec(w):
        f = [w @ given[key][:, MAIN_INDEX] for key in HELD]
        s = [(w * scale[key] * bess) @ given[key][:, MAIN_INDEX] for key in HELD]
        return np.concatenate(f + s)

    # candidate, rank 9
    four = em([given[q] for q in PAIRS], [k["pair"][q] for q in PAIRS], s9, its)
    weights = {"four_pairs": four}
    info = {"spin_scale": scale, "spin_detected": eta}
    if rivals:
        # rank 8: three tables fix everything but how the x34 weight outside route A divides between B and C
        raw8 = em([given[q] for q in ("25", "26", "35")], [k["pair"][q] for q in ("25", "26", "35")], s8, its)
        three = raw8.copy()
        b0, b34, c0, c34 = (STATES.index(s) for s in ("B", "B-x34", "C", "C-x34"))
        x, nb, nc = raw8[b34] + raw8[c34], raw8[b0] + raw8[b34], raw8[c0] + raw8[c34]
        three[b34], three[c34] = x * nb / (nb + nc), x * nc / (nb + nc)
        three[b0], three[c0] = nb - three[b34], nc - three[c34]
        # rank 6: the rule of T594
        six = em([given[q][SIX] for q in HELD], [k["pair"][q] for q in HELD], s6, its)
        route6 = np.zeros(9)
        route6[SIX] = six
        # rank 7: T594 plus the share of late third returns in a cohort that carries the third pointer alone
        late = k["single"]["third"][1] / k["single"]["third"].sum()
        p34 = min(max((late - R["third"]["early"][1]) / (R["third"]["late"][1] - R["third"]["early"][1]), 0.0), 1.0)
        share = min(p34 / route6[[STATES.index(r) for r in "ABC"]].sum(), 1.0)
        alone = route6.copy()
        for r in "ABC":
            i, j = STATES.index(r), STATES.index(r + "-x34")
            alone[j], alone[i] = share * route6[i], (1 - share) * route6[i]
        weights.update({"three_pairs": three, "third_alone": alone, "three_route": route6})
        info.update({"start": (four, three, six), "x34_share_third_alone": p34})
    info["weights"] = weights
    return {m: vec(w) for m, w in weights.items()}, {"coil_off_x_pair_" + key: scale[key] for key in HELD}, info


def sampling_cov(v, eta, n):
    """Multinomial covariance of (frequencies, spin sums) per issued preparation; the two held cohorts are independent."""
    C = np.zeros((16, 16))
    for i, key in enumerate(HELD):
        fi, si = slice(4 * i, 4 * i + 4), slice(8 + 4 * i, 8 + 4 * i + 4)
        f, s = v[fi], v[si]
        C[fi, fi] = (np.diag(f) - np.outer(f, f)) / n
        C[si, si] = (np.diag(f * eta[key]) - np.outer(s, s)) / n
        C[fi, si] = (np.diag(s) - np.outer(f, s)) / n
        C[si, fi] = C[fi, si].T
    return C


def resample(k, rng):
    multi = lambda n: rng.multinomial(int(n.sum()), n / n.sum()).astype(float)
    return {"cal": {p: {b: multi(k["cal"][p][b]) for b in ("early", "late")} for p in POINTERS}, "single": {p: multi(k["single"][p]) for p in POINTERS},
            "pair": {key: multi(k["pair"][key]) for key in PAIRS}, "analyzer": {key: multi(k["analyzer"][key]) for key in HELD}}


def least_constrained(weight_draws):
    """The unit contrast of the nine candidate weights with the largest bootstrap variance, and its standard deviation;
    also the contrast that only the (third, sixth) table fixes: the x34 weight on route B minus that on route C."""
    w = np.array(weight_draws)
    val, vec = np.linalg.eigh(np.cov(w.T, ddof=1))
    v = vec[:, -1] * (1 if vec[np.argmax(np.abs(vec[:, -1])), -1] > 0 else -1)
    split = w[:, STATES.index("B-x34")] - w[:, STATES.index("C-x34")]
    return {"sd": float(math.sqrt(val[-1])), "coefficients": dict(zip(STATES, v.tolist())), "second_largest_sd": float(math.sqrt(val[-2])),
            "sd_of_x34_weight_on_B_minus_C": float(np.std(split, ddof=1)), "sd_of_each_weight": dict(zip(STATES, np.std(w, axis=0, ddof=1).tolist()))}


def main(com_path, out_path):
    com = json.load(open(com_path))
    k = counts(com)
    vecs, ctl, info = model_vectors(k)
    rng = np.random.default_rng(SEED)
    boot, bctl, bw = {m: [] for m in vecs}, {c: [] for c in ctl}, []
    for _ in range(DRAWS):
        v, c, i = model_vectors(resample(k, rng), 1 + GRADIENT_SD * rng.standard_normal(), info["start"])
        bw.append(i["weights"]["four_pairs"])
        for m in vecs:
            boot[m].append(v[m])
        for c_ in ctl:
            bctl[c_].append(c[c_])
    out = {"lane": "PROBE-0014", "agent": "B", "kind": "frozen forecasts from public commissioning records", "labels": LABELS, "issued_per_pair_cohort": N_HELD,
           "pairs": {key: list(PAIRS[key]) for key in HELD}, "states": STATES, "main_cells": MAIN, "bessel_fundamental": dict(zip(STATES, J.tolist())),
           "state_weights": {m: dict(zip(STATES, info["weights"][m].tolist())) for m in RULES},
           "x34_share_third_alone": float(info["x34_share_third_alone"]),
           "least_constrained_contrast_of_candidate_weights": least_constrained(bw),
           "spin_scale": {key: float(v) for key, v in info["spin_scale"].items()}, "models": {}, "controls": {}}
    for m in RULES:
        v = vecs[m]
        cal = np.cov(np.array(boot[m]).T, ddof=1)
        out["models"][m] = {"mean": v.tolist(), "cov": (cal + sampling_cov(v, info["spin_detected"], N_HELD)).tolist(), "calibration_cov": cal.tolist()}
    for c_, v in ctl.items():
        key = c_[-2:]
        out["controls"][c_] = {"mean": float(v), "sd": float(math.sqrt(np.var(bctl[c_], ddof=1) + (info["spin_detected"][key] - v ** 2) / N_CONTROL))}
    json.dump(out, open(out_path, "w"), indent=1)
    open(out_path, "a").write("\n")


if __name__ == "__main__":
    main(*sys.argv[1:3])
