"""Agent B · PROBE-0020 · registered scorer.  Standard library only.

Usage: python3 score.py inputs/calibration.json READINGS.json OUT.json

READINGS.json = {"held_out": [{"id": "MASER-2020", "H0": "73.9", "u_plus": "3.0", "u_minus": "3.0", "statistical_only": false}, ...]}

For each calibration c (the ruler, the ladder) and each held-out reading i:
    z = (H_i - H_c) / sqrt(u_i^2 + u_c^2),  u_i the side of the reading's uncertainty that faces H_c.
K1: the largest |z| over the registered readings against the two-sided family-wise 99% limit for four.
K2: the inverse-variance mean of the readings (each with the side facing H_c), against H_c, at 2.576; the four
    methods share no instrument and are treated as independent.
A calibration transfers if K1 and K2 both hold.

Verdict.  PASS: the ruler transfers and the ladder does not.  FAIL-TRANSFER: the ruler does not transfer (the output
says whether the ladder does).  UNRESOLVED: both transfer.  UNRESOLVED-INCOMPLETE: fewer than three readings.
Reported beside it, not part of it: the same two checks with each reading left out in turn, and the two readings whose
distance comes from a clock (lens delays, siren) pooled on their own.
"""
import json, sys
from statistics import NormalDist

cal, readings = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
reg = [s["id"] for s in cal["held_out_sources"]]
got = {h["id"]: h for h in readings["held_out"]}
assert set(got) <= set(reg), "a reading is not in the register"
LIMIT, Z2 = NormalDist().inv_cdf(1 - 0.005 / len(reg)), 2.5758293035489004
CLOCK = ("LENS-latest", "SIREN-GW170817")


def side(h, target):
    return float(h["u_minus"] if float(h["H0"]) > target else h["u_plus"])


def check(ids, Hc, uc):
    zs = {i: (float(got[i]["H0"]) - Hc) / (side(got[i], Hc) ** 2 + uc ** 2) ** 0.5 for i in ids}
    w = {i: side(got[i], Hc) ** -2 for i in ids}
    mean = sum(w[i] * float(got[i]["H0"]) for i in ids) / sum(w.values())
    sd = sum(w.values()) ** -0.5
    zp = (mean - Hc) / (sd * sd + uc * uc) ** 0.5
    k1, k2 = max(map(abs, zs.values())) <= LIMIT, abs(zp) <= Z2
    return {"z": zs, "largest_abs_z": max(map(abs, zs.values())), "K1_family": k1, "pooled_mean": mean, "pooled_sd": sd, "pooled_z": zp, "K2_pooled": k2, "transfers": k1 and k2}


ids = [i for i in reg if i in got]
out = {"lane": "PROBE-0020", "agent": "B", "kind": "retrospective comparison of published measurements", "synthetic": bool(readings.get("synthetic", False)),
       "units": "km/s/Mpc", "family_limit_99": LIMIT, "pooled_limit_99": Z2, "missing_ids": [i for i in reg if i not in got],
       "held_out": {i: {"H0": float(got[i]["H0"]), "u_plus": float(got[i]["u_plus"]), "u_minus": float(got[i]["u_minus"]), "statistical_only": bool(got[i].get("statistical_only", False))} for i in ids}}
if len(ids) < 3:
    verdict = "UNRESOLVED-INCOMPLETE: fewer than three one-step readings were found and admitted"
else:
    res = {name: check(ids, float(c["H0"]), float(c["u"])) for name, c in cal["calibrations"].items()}
    out["calibrations"] = res
    out["leave_one_out_not_in_the_decision"] = {drop: {name: {k: v for k, v in check([i for i in ids if i != drop], float(c["H0"]), float(c["u"])).items() if k in ("largest_abs_z", "pooled_mean", "pooled_sd", "pooled_z", "transfers")}
                                                       for name, c in cal["calibrations"].items()} for drop in ids}
    clock = [i for i in ids if i in CLOCK]
    if clock:
        out["distances_read_from_clocks_not_in_the_decision"] = {name: {k: v for k, v in check(clock, float(c["H0"]), float(c["u"])).items() if k in ("pooled_mean", "pooled_sd", "pooled_z")} for name, c in cal["calibrations"].items()}
    r, l = res["ruler"]["transfers"], res["ladder"]["transfers"]
    verdict = ("UNRESOLVED: both calibrations predict the one-step readings" if r and l else
               "PASS: the ruler's rate predicts the one-step readings and the ladder's does not" if r else
               "FAIL-TRANSFER: the ruler's rate does not predict the one-step readings; the ladder's does" if l else
               "FAIL-TRANSFER: the ruler's rate does not predict the one-step readings; nor does the ladder's")
out["verdict"] = verdict
json.dump(out, open(sys.argv[3], "w"), indent=1)
open(sys.argv[3], "a").write("\n")
print(verdict)
