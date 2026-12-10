"""Agent B · PROBE-0014 · pre-freeze event-level check of the frequency part of the statistic.  Nothing sealed.

Usage: python3 frequency_check.py RUNS OUT.json [PROCESSES]      (run from the rehearsal/ folder)

Configuration i is `instrument.py init --rehearsal frequency-i`.  Each run issues the commissioning records event by
event, forms the frequency forecasts of the candidate and of the three-route rule with a 400-draw bootstrap, then issues
both held cohorts event by event with the analyzer off and scores the eight frequency coordinates.  If the covariance
is right the statistic follows chi-square with eight degrees of freedom: mean 8, 1% above 20.09.
"""
import hashlib, json, os, sys, tempfile
from multiprocessing import Pool
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import forecast as F
import instrument as I

LIMIT_8, DRAWS = 20.090235029663233, 400


def one(i):
    d = tempfile.mkdtemp()
    I.initialize(d + "/config.json", d + "/commitment.json", "frequency-%d" % i)
    I.commission(d + "/config.json", d)
    config = json.load(open(d + "/config.json"))
    k = F.counts(json.load(open(d + "/commissioning.json")))
    vecs, _ctl, info = F.model_vectors(k)
    rng = np.random.default_rng(F.SEED)
    boot = {m: [] for m in ("four_pairs", "three_route")}
    for _ in range(DRAWS):
        v = F.model_vectors(F.resample(k, rng), 1 + F.GRADIENT_SD * rng.standard_normal(), info["start"])[0]
        for m in boot:
            boot[m].append(v[m][:8])
    material, y = hashlib.sha256(("frequency-held|%d" % i).encode()).hexdigest(), []
    for key in F.HELD:
        c = I.cohort(I.N_PAIR_HELD, config, material, "held/primary-" + key, pointers=I.PAIRS[key], analyse=False)
        ci = I.cell_index(c, I.PAIRS[key])
        y += [float(np.sum(ci == j)) / I.N_PAIR_HELD for j in F.MAIN_INDEX]
    y, out = np.array(y), {"label": "frequency-%d" % i}
    for m in boot:
        cov = np.cov(np.array(boot[m]).T, ddof=1) + F.sampling_cov(vecs[m], info["spin_detected"], F.N_HELD)[:8, :8]
        dlt = y - vecs[m][:8]
        out[m] = float(dlt @ np.linalg.solve(cov, dlt))
        out[m + "_z"] = (dlt / np.sqrt(np.diag(cov))).tolist()
    return out


if __name__ == "__main__":
    runs, out_path = int(sys.argv[1]), sys.argv[2]
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 1) as pool:
        rows = pool.map(one, range(runs), chunksize=1)
    out = {"study": "PROBE-0014 event-level check of the frequency statistic", "runs": runs, "bootstrap_draws": DRAWS, "expected_mean": 8.0, "limit_99": LIMIT_8}
    for m in ("four_pairs", "three_route"):
        q = np.array([r[m] for r in rows])
        z = np.array([r[m + "_z"] for r in rows])
        out[m] = {"mean_Q": float(q.mean()), "standard_error_of_mean": float(q.std(ddof=1) / np.sqrt(runs)), "above_limit": int((q > LIMIT_8).sum()),
                  "rms_z_by_coordinate": dict(zip(F.LABELS[:8], np.sqrt((z ** 2).mean(axis=0)).tolist()))}
    out["rows"] = rows
    json.dump(out, open(out_path, "w"), indent=1)
    open(out_path, "a").write("\n")
    print({m: (round(out[m]["mean_Q"], 2), round(out[m]["standard_error_of_mean"], 2), out[m]["above_limit"]) for m in ("four_pairs", "three_route")})
