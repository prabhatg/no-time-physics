#!/usr/bin/env python3
"""PROBE-0036 · evaluator.  Usage: python3 evaluator/score.py design.json public.json <vault dir> calls.json score.json
Reads the public packet, the opened vault and the predictor's committed calls.  Never runs the generator or the predictor.
Primary arm, structural checks and inhomogeneous transfer are reported separately; the no-go ledger is part of the output."""
import json, math, sys
D, pub, vault, calls, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
D = json.load(open(D)); pub = json.load(open(pub)); T = json.load(open(vault + "/truth.json")); C = json.load(open(calls))["calls"]; tol = D["relative_tolerance"]
R = {r["id"]: r for r in pub["routes"]}; N = D["parameters"]["trials"]
def obs(i): t = T[i]; return dict(cycles=t["cycles"], hazard=-math.log(t["survivors"] / R[i]["trials"]))
def check(i, rival):
    c = C.get(i, {}); 
    if rival not in c: return dict(passed=False, refused=c.get("refused", "missing call"))
    o = obs(i); e = {k: abs(c[rival][k] - o[k]) / abs(o[k]) for k in ("cycles", "hazard")}
    return dict(passed=all(v <= tol for v in e.values()), rel_error=e)
by = lambda cls: sorted([i for i in T if T[i]["cls"] == cls], key=lambda i: T[i]["label"])
res = {"runs": {}}
for i in T: res["runs"][T[i]["label"]] = {rv: check(i, rv) for rv in ("tagged", "pooled", "order")}
prim = by("primary"); pool = by("pooling")
tag_ok = all(res["runs"][T[i]["label"]]["tagged"]["passed"] for i in prim + pool)
# primary route ratio: tagged route interval units, world P1 over P2, against the true ratio of proper intervals, same sign pattern
ratios = []
for tag in ("plus", "minus"):
    a = next(i for i in prim if T[i]["label"] == "primary-P1-" + tag); b = next(i for i in prim if T[i]["label"] == "primary-P2-" + tag)
    if "tagged" in C.get(a, {}) and "tagged" in C.get(b, {}):
        pr = C[a]["tagged"]["route_interval_units"] / C[b]["tagged"]["route_interval_units"]; tr = sum(T[a]["taus"]) / sum(T[b]["taus"])
        ratios.append(dict(signs=tag, predicted=pr, truth=tr, rel_error=abs(pr - tr) / tr))
    else: ratios.append(dict(signs=tag, predicted=None, truth=None, rel_error=float("inf")))
ratio_ok = all(r["rel_error"] <= tol for r in ratios)
res["primary_arm"] = "PASS-HOLDOUT" if tag_ok and ratio_ok else "FAIL-HOLDOUT"
res["primary_detail"] = dict(tagged_passes="%d of %d" % (sum(res["runs"][T[i]["label"]]["tagged"]["passed"] for i in prim + pool), len(prim + pool)), route_ratios=ratios,
    order_passes_primary="%d of 4" % sum(res["runs"][T[i]["label"]]["order"]["passed"] for i in prim), pooled_passes_pooling="%d of 2" % sum(res["runs"][T[i]["label"]]["pooled"]["passed"] for i in pool))
# structure
st = {}
hp, hq = pool
st["pooling_inputs_equal_in_total"] = sum(R[hp]["counts"]) == sum(R[hq]["counts"])
for name in ("source_drift", "fixed_density_shape", "shared_clock_response"):
    x = next(i for i in T if T[i]["pair"] == name and T[i]["world"] == "X"); y = next(i for i in T if T[i]["pair"] == name and T[i]["world"] == "Y")
    same = R[x]["counts"] == R[y]["counts"] and R[x]["sign"] == R[y]["sign"] and R[x]["trials"] == R[y]["trials"]
    ox, oy = obs(x), obs(y); disj = {k: abs(ox[k] - oy[k]) > tol * (abs(ox[k]) + abs(oy[k])) for k in ox}
    st[name] = dict(inputs_identical=same, bands_disjoint=disj, collision=same and any(disj.values()),
                    tagged_passes=[res["runs"][T[x]["label"]]["tagged"]["passed"], res["runs"][T[y]["label"]]["tagged"]["passed"]])
res["structure"] = "COLLISIONS-EXACT" if st["pooling_inputs_equal_in_total"] and all(st[n]["collision"] for n in ("source_drift", "fixed_density_shape", "shared_clock_response")) else "COLLISION-BROKEN"
res["structure_detail"] = st
tr = by("transfer")[0]; res["transfer"] = dict(tagged=res["runs"][T[tr]["label"]]["tagged"], note="inhomogeneous generator: counts follow the volume integral, clocks the centreline integral")
res["no_go_ledger"] = [
    dict(adversary="source drift", record_blind_because="the count law depends on density x volume only", missing_datum="an independent source-density calibration on the held route, or a second channel with a different exponent and a common gain (registered extension)"),
    dict(adversary="fixed-density shape", record_blind_because="cell-tagged totals average the factor over the diamond", missing_datum="a resolved spatial point pattern inside the cell, or a centreline-only channel"),
    dict(adversary="shared clock response", record_blind_because="the event source does not see the clocks", missing_datum="a witness clock with a known different response to the shared cause"),
    dict(adversary="inhomogeneous factor", record_blind_because="sqrt of the mean of a^2 differs from the mean of a", missing_datum="the within-cell profile, or a centreline channel")]
res["verdict"] = "%s; %s; transfer %s" % (res["primary_arm"], res["structure"], "within 1%" if res["transfer"]["tagged"]["passed"] else "outside 1%")
json.dump(res, open(out, "w"), indent=1, sort_keys=True); print(res["verdict"])
