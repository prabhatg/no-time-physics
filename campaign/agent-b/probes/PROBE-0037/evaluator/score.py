#!/usr/bin/env python3
"""PROBE-0037 · evaluator.  Usage: python3 evaluator/score.py design.json public.json <vault dir> calls.json score.json
Reads the public packet, the opened vault and Agent A's committed calls.  Never runs the generator or a predictor.
The consistency test is computed here from the public packet alone (evaluator/consistency.py).
Primary arm, baseline, consistency, structure and transfer are reported separately; the no-go ledger is part of the output."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from consistency import calibration_corners, route_test
Dp, pubp, vault, callp, out = sys.argv[1:6]
D = json.load(open(Dp)); pub = json.load(open(pubp)); T = json.load(open(vault + "/truth.json")); C = json.load(open(callp))["calls"]
tol = D["relative_tolerance"]; level = D["consistency_test"]["route_level"]; RIV = D["calls_schema"]["rivals"]
R = {r["id"]: r for r in pub["routes"]}
def obs(i): t = T[i]; return dict(cycles=t["cycles"], hazard=-math.log(t["survivors"] / R[i]["trials"]))
def check(i, rival):
    c = C.get(i, {})
    if "refused" in c: return dict(passed=False, refused=c["refused"])
    v = c.get(rival)
    if v is None: return dict(passed=False, refused="missing call")
    if not isinstance(v, dict): return dict(passed=False, refused="malformed call")
    if "refused" in v: return dict(passed=False, refused=v["refused"])
    if not all(k in v for k in ("cycles", "hazard")): return dict(passed=False, refused="malformed call")
    o = obs(i); e = {k: abs(v[k] - o[k]) / abs(o[k]) for k in ("cycles", "hazard")}
    return dict(passed=all(x <= tol for x in e.values()), rel_error=e)
def label(i): return T[i]["label"]
by = lambda case: sorted([i for i in T if T[i]["case"] == case], key=label)
res = {"runs": {}}
for i in T: res["runs"][label(i)] = {rv: check(i, rv) for rv in RIV}
passed = lambda i, rv: res["runs"][label(i)][rv]["passed"]
# --- consistency test, from the public packet only
centre, corners = calibration_corners(pub["calibration"], D["consistency_test"]["calibration_k_sigma"])
cons = {label(i): route_test(R[i], corners, level) for i in T}
res["consistency_test"] = dict(exposure_centre=centre, route_level=level, routes=cons)
flag = lambda i: cons[label(i)]["flagged"]
# --- primary arm, per estimator
prim = by("primary")
def ratio_checks(rv):
    out_ = []
    for tag in ("plus", "minus"):
        a = next(i for i in prim if label(i) == "primary-P1-" + tag); b = next(i for i in prim if label(i) == "primary-P2-" + tag)
        ca, cb = C.get(a, {}).get(rv), C.get(b, {}).get(rv)
        if isinstance(ca, dict) and isinstance(cb, dict) and "route_interval_units" in ca and "route_interval_units" in cb:
            pr = ca["route_interval_units"] / cb["route_interval_units"]; tr = sum(T[a]["taus"]) / sum(T[b]["taus"])
            out_.append(dict(signs=tag, predicted=pr, truth=tr, rel_error=abs(pr - tr) / tr))
        else: out_.append(dict(signs=tag, predicted=None, truth=None, rel_error=float("inf")))
    return out_
est = {}
for rv in ("E1", "E2"):
    rc = ratio_checks(rv); ok = all(passed(i, rv) for i in prim) and all(r["rel_error"] <= tol for r in rc)
    est[rv] = dict(verdict="PASS" if ok else "FAIL", passes="%d of %d" % (sum(passed(i, rv) for i in prim), len(prim)), route_ratios=rc)
res["primary_arm"] = "PASS-HOLDOUT" if all(est[r]["verdict"] == "PASS" for r in ("E1", "E2")) else \
    "FAIL-HOLDOUT (%s)" % ", ".join("%s %s" % (r, est[r]["verdict"]) for r in ("E1", "E2"))
res["primary_detail"] = est
# --- T627 volume-only baseline: registered as biased beyond 1% in every primary run
biased = [not passed(i, "volume_only") for i in prim]
res["baseline"] = "BASELINE-BIASED" if all(biased) else "BASELINE-NOT-BIASED"
res["baseline_detail"] = {label(i): res["runs"][label(i)]["volume_only"] for i in prim}
# --- consistency arm: the registered pattern of flags and the single-channel case
ve = by("volume_efficiency"); gl = by("gain_law_collision"); sh = by("shared_clock_response"); tr_ = by("transfer")
reg = dict(
    primary_not_flagged=all(not flag(i) for i in prim),
    volume_efficiency_flagged=all(flag(i) for i in ve),
    volume_efficiency_E2_within=all(passed(i, "E2") for i in ve),
    volume_efficiency_E1_outside=all(not passed(i, "E1") for i in ve),
    gain_law_pair_not_flagged=all(not flag(i) for i in gl),
    shared_clock_pair_not_flagged=all(not flag(i) for i in sh),
    transfer_flagged=all(flag(i) for i in tr_))
res["consistency_arm"] = "CONSISTENCY-AS-REGISTERED" if all(reg.values()) else "CONSISTENCY-NOT-AS-REGISTERED"
res["consistency_detail"] = reg
# --- structure: exact collisions
st = {}
for name in ("gain_law", "shared_clock"):
    x = next(i for i in T if T[i]["pair"] == name and T[i]["world"] == "X"); y = next(i for i in T if T[i]["pair"] == name and T[i]["world"] == "Y")
    same = R[x]["counts"] == R[y]["counts"] and R[x]["sign"] == R[y]["sign"] and R[x]["trials"] == R[y]["trials"]
    ox, oy = obs(x), obs(y); disj = {k: abs(ox[k] - oy[k]) > tol * (abs(ox[k]) + abs(oy[k])) for k in ox}
    st[name] = dict(inputs_identical=same, bands_disjoint=disj, collision=same and any(disj.values()),
                    consistency_flags=[flag(x), flag(y)], E1_passes=[passed(x, "E1"), passed(y, "E1")], E2_passes=[passed(x, "E2"), passed(y, "E2")])
res["structure"] = "COLLISIONS-EXACT" if all(st[n]["collision"] for n in st) else "COLLISION-BROKEN"
res["structure_detail"] = st
# --- inhomogeneous transfer, reported on its own
t0 = tr_[0]
res["transfer"] = dict(E2=res["runs"][label(t0)]["E2"], E1=res["runs"][label(t0)]["E1"], volume_only=res["runs"][label(t0)]["volume_only"],
                       flagged=flag(t0), registered="E1 biased, the consistency test flags the gate mismatch, E2 recovers the centreline interval under the supplied worldline law")
res["transfer_verdict"] = "E2 %s; E1 %s; %s" % ("within 1%" if res["transfer"]["E2"]["passed"] else "outside 1%",
                                                "within 1%" if res["transfer"]["E1"]["passed"] else "outside 1%",
                                                "flagged" if res["transfer"]["flagged"] else "not flagged")
res["no_go_ledger"] = [
    dict(adversary="gains (1, r, r^2) on (Z, L, V)", record_blind_because="a gain that follows each channel's exponent multiplies every mean exactly as a scale change by r does; the conditional test is free of scale by construction",
         missing_datum="an efficiency measured from the records themselves (paired births seen in two channels: coincidence counting), detectors exchanged between channels so that a gain attaches to a detector, or a channel whose count depends on size through an internal length (interference zeros, a normalized pair correlation)"),
    dict(adversary="shared clock response", record_blind_because="no count channel sees the target clocks' response", missing_datum="a witness clock with a known different response to the shared cause"),
    dict(adversary="inhomogeneous gate (transfer)", record_blind_because="the volume channel averages a^2 over the diamond and the worldline channel a along the centreline; E2 succeeds only because the worldline channel is interval-sensitive",
         missing_datum="a clock-free datum for the within-gate profile")]
res["verdict"] = "%s; %s; %s; %s; transfer: %s" % (res["primary_arm"], res["baseline"], res["consistency_arm"], res["structure"], res["transfer_verdict"])
json.dump(res, open(out, "w"), indent=1, sort_keys=True); print(res["verdict"])
