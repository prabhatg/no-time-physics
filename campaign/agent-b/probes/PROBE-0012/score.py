"""Agent B · PROBE-0012 · registered scorer.

Usage: python3 score.py FORECASTS.json HELD.json OUT.json [PEER.json ...]

Each rule's statistic is Q = (y - mean)^T V^-1 (y - mean) on the sixteen frozen coordinates, against the 99% limit for
sixteen degrees of freedom.  A peer file needs "labels" (the same sixteen, same order), "mean" and "cov".
Each coil-off control is compared with its forecast at the family-wise 99% limit for two controls.
"""
import json, sys
import numpy as np

LIMIT, Z_TWO = 31.999926908815176, 2.807033768343811           # chi-square 99% at 16 degrees of freedom; normal 99% two-sided, two controls
fc, held = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
cells, pairs = fc["main_cells"], list(fc["pairs"])
N = fc["issued_per_pair_cohort"]
assert all(held["primary"][k]["issued"] == N and held["primary"][k]["pointers"] == fc["pairs"][k] for k in pairs)
y = np.array([held["primary"][k]["cells"][c] / N for k in pairs for c in cells]
             + [(held["primary"][k]["spin_plus"][c] - held["primary"][k]["spin_minus"][c]) / N for k in pairs for c in cells])


def quad(mean, cov):
    mean, cov = np.array(mean), np.array(cov)
    d = y - mean
    s = np.sqrt(np.diag(cov))
    z = np.linalg.solve(np.linalg.cholesky(cov / np.outer(s, s)), d / s)
    q = float(z @ z)
    qf = float(d[:8] @ np.linalg.solve(cov[:8, :8], d[:8]))
    return {"Q": q, "limit_99": LIMIT, "inside": q <= LIMIT, "Q_frequencies": qf, "Q_spin_given_frequencies": q - qf, "marginal_z": dict(zip(fc["labels"], (d / s).tolist()))}


out = {"lane": "PROBE-0012", "agent": "B", "kind": "simulation score", "labels": fc["labels"], "observed": y.tolist(), "issued_per_pair_cohort": N,
       "models": {m: quad(v["mean"], v["cov"]) for m, v in fc["models"].items()}, "peers": {}, "controls": {}}
for path in sys.argv[4:]:
    peer = json.load(open(path))
    assert peer["labels"] == fc["labels"], "peer labels differ"
    out["peers"][path.split("/")[-1]] = quad(peer["mean"], peer["cov"])
for k, f in fc["controls"].items():
    c = held["controls"][k]
    obs = (c["plus"] - c["minus"]) / c["issued"]
    out["controls"][k] = {"observed": obs, "forecast": f["mean"], "z": (obs - f["mean"]) / f["sd"]}
out["conditional_spin"], out["counts"] = {}, {}
for j, k in enumerate(pairs):
    p = held["primary"][k]
    for i, c in enumerate(cells):
        a, b = 4 * j + i, 8 + 4 * j + i
        out["conditional_spin"]["%s_%s" % (k, c)] = {"observed": (p["spin_plus"][c] - p["spin_minus"][c]) / max(1, p["cells"][c]), "particles": p["cells"][c],
                                                    **{m: fc["models"][m]["mean"][b] / fc["models"][m]["mean"][a] for m in fc["models"]}}
    out["counts"][k] = {"issued": N, "both_pointers_read": int(sum(p["cells"][c] for c in cells)),
                        "a_pointer_missing": int(sum(v for c, v in p["cells"].items() if "missing" in c)), "spin_missing": int(sum(p["spin_missing"].values()))}
m = out["models"]
k = {"K1_candidate_inside": m["candidate"]["inside"], "K2_own_pair_rival_outside": not m["own_pair"]["inside"],
     "K3_ignores_second_rival_outside": not m["ignores_second"]["inside"], "K4_both_coil_off_controls_inside": all(abs(c["z"]) <= Z_TWO for c in out["controls"].values())}
out["checks"] = k
out["verdict"] = ("PASS: two pair-linked cohorts together predict the terminal spin; each cohort alone and the route alone do not" if all(k.values()) else
                  "FAIL-FORECAST: the candidate or a control left its region" if not (k["K1_candidate_inside"] and k["K4_both_coil_off_controls_inside"]) else
                  "FAIL-DISCRIMINATION: the candidate holds and a rival was not excluded")
json.dump(out, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
print(out["verdict"])
print({a: round(b["Q"], 2) for a, b in m.items()}, {a: round(b["z"], 2) for a, b in out["controls"].items()})
