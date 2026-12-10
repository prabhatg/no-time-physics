"""Agent B · PROBE-0009 · registered scorer.

Usage: python3 score.py FORECASTS.json HELD.json OUT.json [PEER.json ...]

Each rule's statistic is Q = (y - mean)^T V^-1 (y - mean) on the twelve frozen coordinates, against the 99% limit for
twelve degrees of freedom.  A peer file needs "labels" (the same twelve, same order), "mean" and "cov".
"""
import json, sys
import numpy as np

LIMIT, Z99 = 26.216967305535853, 2.5758293035489004
fc, held = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
p = held["primary"]
N = p["issued"]
assert N == fc["issued"]
cells = fc["main_cells"]
y = np.array([p["cells"][c] / N for c in cells] + [(p["spin_plus"][c] - p["spin_minus"][c]) / N for c in cells])


def quad(mean, cov):
    mean, cov = np.array(mean), np.array(cov)
    d = y - mean
    s = np.sqrt(np.diag(cov))
    z = np.linalg.solve(np.linalg.cholesky(cov / np.outer(s, s)), d / s)
    q = float(z @ z)
    qf = float(d[:6] @ np.linalg.solve(cov[:6, :6], d[:6]))
    return {"Q": q, "limit_99": LIMIT, "inside": q <= LIMIT, "Q_frequencies": qf, "Q_spin_given_frequencies": q - qf, "marginal_z": dict(zip(fc["labels"], (d / s).tolist()))}


out = {"lane": "PROBE-0009", "agent": "B", "kind": "simulation score", "labels": fc["labels"], "observed": y.tolist(), "issued": N,
       "models": {m: quad(v["mean"], v["cov"]) for m, v in fc["models"].items()}, "peers": {}, "controls": {}}
for path in sys.argv[4:]:
    peer = json.load(open(path))
    assert peer["labels"] == fc["labels"], "peer labels differ"
    out["peers"][path.split("/")[-1]] = quad(peer["mean"], peer["cov"])
for k, f in fc["controls"].items():
    c = held["controls"][k]
    obs = (c["plus"] - c["minus"]) / c["issued"]
    out["controls"][k] = {"observed": obs, "forecast": f["mean"], "z": (obs - f["mean"]) / f["sd"]}
out["conditional_spin"] = {c: {"observed": (p["spin_plus"][c] - p["spin_minus"][c]) / max(1, p["cells"][c]), "particles": p["cells"][c],
                               "candidate": fc["models"]["candidate"]["mean"][6 + i] / fc["models"]["candidate"]["mean"][i],
                               "last_two_records": fc["models"]["last_two_records"]["mean"][6 + i] / fc["models"]["last_two_records"]["mean"][i]} for i, c in enumerate(cells)}
out["counts"] = {"issued": N, "all_three_read_in_a_reachable_cell": int(sum(p["cells"][c] for c in cells)),
                 "all_three_read_in_an_unreachable_cell": int(sum(v for c, v in p["cells"].items() if "missing" not in c and c not in cells)),
                 "at_least_one_pointer_missing": int(sum(v for c, v in p["cells"].items() if "missing" in c)), "spin_missing": int(sum(p["spin_missing"].values()))}
m = out["models"]
k = {"K1_candidate_inside": m["candidate"]["inside"], "K2_separate_second_return_outside": not m["separate_second"]["inside"],
     "K3_last_two_records_outside": not m["last_two_records"]["inside"], "K4_coil_off_control_inside": abs(out["controls"]["coil_off_x"]["z"]) <= Z99}
out["checks"] = k
out["verdict"] = ("PASS: three linked records predict the terminal spin; a separately read second return and the last two records alone do not" if all(k.values()) else
                  "FAIL-FORECAST: the candidate or its control left its region" if not (k["K1_candidate_inside"] and k["K4_coil_off_control_inside"]) else
                  "FAIL-DISCRIMINATION: the candidate holds and a rival was not excluded")
json.dump(out, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
print(out["verdict"])
print({a: round(b["Q"], 2) for a, b in m.items()}, {a: round(b["z"], 2) for a, b in out["controls"].items()})
