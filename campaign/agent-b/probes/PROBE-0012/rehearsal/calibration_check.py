"""Agent B · PROBE-0012 · pre-freeze check of the candidate's covariance at the count level.  Synthetic.

Usage: python3 calibration_check.py REPLICATES OUT.json      (run from the rehearsal/ folder)

The event-level instrument is too slow to repeat hundreds of times.  This draws commissioning and held COUNTS directly
from a known truth (weights and exchange probabilities of the public rehearsal configuration; pointer efficiency 0.97,
misclassification 0.006; contrast 0.889; spin detection 0.98; a gradient standard drawn from its stated uncertainty in
every replicate) and applies the frozen forecast rules and the frozen statistic.  If the candidate's covariance is
right, its statistic follows chi-square with sixteen degrees of freedom: mean 16, 1% above 32.0.
"""
import json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import forecast as F

reps, out_path = int(sys.argv[1]), sys.argv[2]
cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")))
pi = np.array([cfg["weights"][s[0]] * (cfg["swap_probability"][s[0]] if s.endswith("swapped") else 1 - cfg["swap_probability"][s[0]]) for s in F.STATES])
EFF, MIS, CONTRAST, ETA, LIMIT = 0.97, 0.006, 0.889, 0.98, 31.999926908815176
resp = {"early": np.array([EFF * (1 - MIS), EFF * MIS, 1 - EFF]), "late": np.array([EFF * MIS, EFF * (1 - MIS), 1 - EFF])}
given = {key: np.array([[resp[F.IDEAL[s][pair[0]]][a] * resp[F.IDEAL[s][pair[1]]][b] for a in range(3) for b in range(3)] for s in F.STATES]) for key, pair in F.PAIRS.items()}
late_share = {"second": pi[0::2].sum(), "fifth": pi[0] + pi[1], "sixth": pi[:4].sum()}
rng = np.random.default_rng(20261210)
main = [F.CELLS.index(c) for c in F.MAIN]
rows = []
for _ in range(reps):
    gz = rng.standard_normal()
    spin_mean = CONTRAST * (F.J + F.DJ * F.GRADIENT_SD * gz)
    k = {"cal": {p: {b: rng.multinomial(30_000, resp[b]).astype(float) for b in ("early", "late")} for p in F.POINTERS},
         "single": {p: rng.multinomial(20_000, late_share[p] * resp["late"] + (1 - late_share[p]) * resp["early"]).astype(float) for p in F.POINTERS},
         "pair": {key: rng.multinomial(120_000, pi @ given[key]).astype(float) for key in F.PAIRS},
         "analyzer": {key: rng.multinomial(30_000, [ETA * (1 + CONTRAST) / 2, ETA * (1 - CONTRAST) / 2, 1 - ETA]).astype(float) for key in F.PAIRS}}
    y_f, y_s = [], []
    for key in F.PAIRS:
        joint = (pi[:, None] * given[key])[:, :, None] * np.stack([ETA * (1 + spin_mean) / 2, ETA * (1 - spin_mean) / 2, np.full(6, 1 - ETA)], axis=1)[:, None, :]
        n = rng.multinomial(F.N_HELD, joint.ravel()).reshape(6, 9, 3).sum(axis=0)
        y_f += [n[c].sum() / F.N_HELD for c in main]
        y_s += [(n[c, 0] - n[c, 1]) / F.N_HELD for c in main]
    y = np.array(y_f + y_s)
    vecs, _ctl, info = F.model_vectors(k)
    brng = np.random.default_rng(F.SEED)
    multi = lambda v: brng.multinomial(int(v.sum()), v / v.sum()).astype(float)
    boot = []
    for _ in range(F.DRAWS):
        kb = {"cal": {p: {b: multi(k["cal"][p][b]) for b in ("early", "late")} for p in F.POINTERS}, "single": {p: multi(k["single"][p]) for p in F.POINTERS},
              "pair": {key: multi(k["pair"][key]) for key in F.PAIRS}, "analyzer": {key: multi(k["analyzer"][key]) for key in F.PAIRS}}
        boot.append(F.model_vectors(kb, 1 + F.GRADIENT_SD * brng.standard_normal(), info["start"])[0]["candidate"])
    v = vecs["candidate"]
    cov = np.cov(np.array(boot).T, ddof=1) + F.sampling_cov(v, info["spin_detected"], F.N_HELD)
    d = y - v
    q = float(d @ np.linalg.solve(cov, d))
    qf = float(d[:8] @ np.linalg.solve(cov[:8, :8], d[:8]))
    rows.append({"gradient_z": float(gz), "Q": q, "Q_frequencies": qf})
Q = np.array([r["Q"] for r in rows])
out = {"study": "PROBE-0012 count-level calibration check", "synthetic": True, "replicates": reps, "expected_mean": 16.0, "mean_Q": float(Q.mean()), "standard_error_of_mean": float(Q.std(ddof=1) / np.sqrt(reps)),
       "mean_Q_frequencies": float(np.mean([r["Q_frequencies"] for r in rows])), "mean_Q_spin_given_frequencies": float(np.mean([r["Q"] - r["Q_frequencies"] for r in rows])),
       "above_limit": int((Q > LIMIT).sum()), "limit_99": LIMIT, "quantiles": {p: float(np.quantile(Q, float(p))) for p in ("0.5", "0.9", "0.99")}, "rows": rows}
json.dump(out, open(out_path, "w"), indent=1)
open(out_path, "a").write("\n")
print(out["mean_Q"], out["standard_error_of_mean"], out["above_limit"])
