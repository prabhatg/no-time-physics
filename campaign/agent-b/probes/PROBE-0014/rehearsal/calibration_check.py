"""Agent B · PROBE-0014 · pre-freeze check of the candidate's covariance at the count level.  Synthetic.

Usage: python3 calibration_check.py REPLICATES OUT.json [PROCESSES]      (run from the rehearsal/ folder)

This draws commissioning and held COUNTS directly from a known truth (weights and exchange probabilities of the public
rehearsal configuration in config.json; pointer efficiency 0.97, misclassification 0.006; contrast 0.889; spin
detection 0.98; a gradient standard drawn from its stated uncertainty in every replicate) and applies the frozen
candidate rule and the frozen statistic.  If the candidate's covariance is right, its statistic follows chi-square
with sixteen degrees of freedom (mean 16, 1% above 32.0) and its frequency part chi-square with eight (mean 8).
The truth has one state of weight exactly zero, as every sealed configuration does.
"""
import json, os, sys
from multiprocessing import Pool
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import forecast as F

cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")))
share = lambda s: cfg["x23_probability"][s[0]] if s.endswith("x23") else cfg["x34_probability"][s[0]] if s.endswith("x34") else 1 - cfg["x23_probability"][s[0]] - cfg["x34_probability"][s[0]]
pi = np.array([cfg["weights"][s[0]] * share(s) for s in F.STATES])
EFF, MIS, CONTRAST, ETA, LIMIT, LIMIT_8 = 0.97, 0.006, 0.889, 0.98, 31.999926908815176, 20.090235029663233
resp = {"early": np.array([EFF * (1 - MIS), EFF * MIS, 1 - EFF]), "late": np.array([EFF * MIS, EFF * (1 - MIS), 1 - EFF])}
R_TRUE = {p: resp for p in F.POINTERS}
given = {key: F.cell_given(R_TRUE, pair) for key, pair in F.PAIRS.items()}
late_share = {p: float(pi[F.BIN[p] == 1].sum()) for p in F.POINTERS}
pure = {p: {"early": 10_000 * int((F.BIN[p] == 0).sum()), "late": 10_000 * int((F.BIN[p] == 1).sum())} for p in F.POINTERS}   # nine pure orders of 10,000 pooled by ideal bin


def one(rep):
    rng = np.random.default_rng([20261210, rep])
    gz = rng.standard_normal()
    spin_mean = CONTRAST * (F.J + F.DJ * F.GRADIENT_SD * gz)
    k = {"cal": {p: {b: rng.multinomial(pure[p][b], resp[b]).astype(float) for b in ("early", "late")} for p in F.POINTERS},
         "single": {p: rng.multinomial(20_000, late_share[p] * resp["late"] + (1 - late_share[p]) * resp["early"]).astype(float) for p in F.POINTERS},
         "pair": {key: rng.multinomial(120_000, pi @ given[key]).astype(float) for key in F.PAIRS},
         "analyzer": {key: rng.multinomial(30_000, [ETA * (1 + CONTRAST) / 2, ETA * (1 - CONTRAST) / 2, 1 - ETA]).astype(float) for key in F.HELD}}
    y_f, y_s = [], []
    for key in F.HELD:
        joint = (pi[:, None] * given[key])[:, :, None] * np.stack([ETA * (1 + spin_mean) / 2, ETA * (1 - spin_mean) / 2, np.full(9, 1 - ETA)], axis=1)[:, None, :]
        n = rng.multinomial(F.N_HELD, joint.ravel()).reshape(9, 9, 3).sum(axis=0)
        y_f += [n[c].sum() / F.N_HELD for c in F.MAIN_INDEX]
        y_s += [(n[c, 0] - n[c, 1]) / F.N_HELD for c in F.MAIN_INDEX]
    y = np.array(y_f + y_s)
    vecs, _ctl, info = F.model_vectors(k)
    brng = np.random.default_rng(F.SEED)
    boot = [F.model_vectors(F.resample(k, brng), 1 + F.GRADIENT_SD * brng.standard_normal(), info["start"], rivals=False)[0]["four_pairs"] for _ in range(F.DRAWS)]
    v = vecs["four_pairs"]
    cov = np.cov(np.array(boot).T, ddof=1) + F.sampling_cov(v, info["spin_detected"], F.N_HELD)
    d = y - v
    return {"gradient_z": float(gz), "Q": float(d @ np.linalg.solve(cov, d)), "Q_frequencies": float(d[:8] @ np.linalg.solve(cov[:8, :8], d[:8])),
            "zero_weight_estimate": float(info["weights"]["four_pairs"][int(np.argmin(pi))])}


if __name__ == "__main__":
    reps, out_path = int(sys.argv[1]), sys.argv[2]
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 1) as pool:
        rows = pool.map(one, range(reps), chunksize=1)
    Q, QF = np.array([r["Q"] for r in rows]), np.array([r["Q_frequencies"] for r in rows])
    out = {"study": "PROBE-0014 count-level calibration check", "synthetic": True, "replicates": reps, "truth_weights": dict(zip(F.STATES, pi.tolist())),
           "expected_mean": 16.0, "mean_Q": float(Q.mean()), "standard_error_of_mean": float(Q.std(ddof=1) / np.sqrt(reps)),
           "mean_Q_frequencies": float(QF.mean()), "frequencies_above_limit": int((QF > LIMIT_8).sum()), "mean_Q_spin_given_frequencies": float((Q - QF).mean()),
           "above_limit": int((Q > LIMIT).sum()), "limit_99": LIMIT, "quantiles": {p: float(np.quantile(Q, float(p))) for p in ("0.5", "0.9", "0.99")},
           "largest_zero_weight_estimate": float(max(r["zero_weight_estimate"] for r in rows)), "rows": rows}
    json.dump(out, open(out_path, "w"), indent=1)
    open(out_path, "a").write("\n")
    print(out["mean_Q"], out["standard_error_of_mean"], out["above_limit"], out["mean_Q_frequencies"])
