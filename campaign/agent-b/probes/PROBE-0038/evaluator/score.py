#!/usr/bin/env python3
"""PROBE-0038 · evaluator.  Usage: python3 evaluator/score.py design.json public.json <vault dir> calls.json score.json
Reads the public packet, the opened vault and Agent A's committed calls; never runs the generator or a reader.
Arms reported separately: primary (fringe estimator F, per gate and both clocks), gain law, refusal, structure (exact
collisions), detector witness (calibration phase steps, Agent B's own fitter), and the reference-free sensitivity."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fringe_fit import fit, phase_step
Dp, pubp, vault, callp, out = sys.argv[1:6]
D = json.load(open(Dp)); pub = json.load(open(pubp)); T = json.load(open(vault + "/truth.json")); C = json.load(open(callp))["calls"]
tol = D["relative_tolerance"]; band = pub["reference_band"]
R = {r["id"]: r for r in pub["routes"]}; L = lambda i: T[i]["label"]; by = lambda case: sorted([i for i in T if T[i]["case"] == case], key=L)
def obs(i): t = T[i]; return dict(cycles=t["cycles"], hazard=-math.log(t["survivors"] / R[i]["trials"]))
def check(i, rv):
    c = C.get(i)
    if c is None: return dict(passed=False, refused="missing route")
    if "refused" in c: return dict(passed=False, refused=c["refused"])
    v = c.get(rv)
    if not isinstance(v, dict): return dict(passed=False, refused="missing call")
    if "refused" in v: return dict(passed=False, refused=v["refused"])
    o = obs(i); e = {k: abs(v[k] - o[k]) / abs(o[k]) for k in ("cycles", "hazard")}; res = dict(rel_error=e, clocks_passed=all(x <= tol for x in e.values()))
    if rv == "F":
        tr = T[i]["scale_ratios"]; ge = [abs(a - b) / b for a, b in zip(v.get("scales", []), tr)]
        res.update(gate_rel_error=ge, gates_passed=len(ge) == 4 and all(x <= tol for x in ge))
        res["passed"] = res["clocks_passed"] and res["gates_passed"]
    else: res["passed"] = res["clocks_passed"]
    return res
RIV = ("F", "E1", "E2", "volume_only")
res = {"runs": {L(i): {rv: check(i, rv) for rv in RIV} for i in T}}
ok = lambda i, rv: res["runs"][L(i)][rv]["passed"]
# primary arm: F on every run where a call is registered (primary, gain law, stress, drift)
scored = by("primary") + by("gain_law") + by("stress") + by("drift")
res["primary_arm"] = "PASS-HOLDOUT" if all(ok(i, "F") for i in scored) else "FAIL-HOLDOUT"
res["primary_detail"] = dict(F_passes="%d of %d" % (sum(ok(i, "F") for i in scored), len(scored)),
    F_max_gate_error=max(max(res["runs"][L(i)]["F"].get("gate_rel_error", [float("inf")]) or [float("inf")]) for i in scored),
    F_max_clock_error=max(max(res["runs"][L(i)]["F"].get("rel_error", {"x": float("inf")}).values()) for i in scored),
    count_estimators_on_primary={rv: "%d of 4" % sum(ok(i, rv) for i in by("primary")) for rv in ("E1", "E2", "volume_only")})
# gain law: F right on both worlds; E1 and E2 wrong on Y (registered)
gx, gy = [next(i for i in by("gain_law") if T[i]["world"] == w) for w in "XY"]
res["gain_law"] = "GAIN-LAW-BROKEN" if ok(gx, "F") and ok(gy, "F") and not ok(gy, "E1") and not ok(gy, "E2") else "GAIN-LAW-NOT-BROKEN"
res["gain_law_detail"] = {w: {rv: ok(i, rv) for rv in RIV} for w, i in (("X", gx), ("Y", gy))}
# refusal: F refused on low contrast, count estimators still scoreable
lc = by("low_contrast")[0]; cl = C.get(lc, {})
res["refusal"] = "REFUSAL-AS-REGISTERED" if isinstance(cl.get("F"), dict) and "refused" in cl["F"] and all(isinstance(cl.get(rv), dict) and "refused" not in cl[rv] for rv in ("E1", "E2")) else "REFUSAL-NOT-AS-REGISTERED"
# structure: exact collisions on the whole admissible payload apart from the opaque id
st = {}
for name in ("coscaled_reference", "shared_clock"):
    x, y = [next(i for i in T if T[i]["pair"] == name and T[i]["world"] == w) for w in "XY"]
    same = {k: R[x][k] for k in R[x] if k != "id"} == {k: R[y][k] for k in R[y] if k != "id"}
    ox, oy = obs(x), obs(y); disj = {k: abs(ox[k] - oy[k]) > tol * (abs(ox[k]) + abs(oy[k])) for k in ox}
    st[name] = dict(payload_identical_apart_from_id=same, clock_bands_disjoint=disj, collision=same and any(disj.values()),
                    F_gate_ratios_pass=[res["runs"][L(x)]["F"].get("gates_passed"), res["runs"][L(y)]["F"].get("gates_passed")],
                    F_clocks_pass=[res["runs"][L(x)]["F"].get("clocks_passed"), res["runs"][L(y)]["F"].get("clocks_passed")])
res["structure"] = "COLLISIONS-EXACT" if all(v["collision"] for v in st.values()) else "COLLISION-BROKEN"
res["structure_detail"] = st
# detector witness: commanded phase step on every calibration pair, Agent B's own fitter
steps = [phase_step(r["fringe"], r["fringe_phase_step"], band) for r in pub["calibration"]]
err = [abs(math.remainder(s - D["parameters"]["fringe"]["phase_step_rad"], 2 * math.pi)) for s in steps]
res["witness"] = "WITNESS-OK" if max(err) <= D["parameters"]["fringe"]["phase_step_tolerance_rad"] else "WITNESS-FAILED"
res["witness_detail"] = dict(max_wrapped_error_rad=max(err), tolerance_rad=D["parameters"]["fringe"]["phase_step_tolerance_rad"], pairs=len(err))
# reference-free sensitivity (reported, not a verdict): scale = f_gate / mean calibration carrier, no route reference
fcal = sum(fit(r["fringe"], band)["f"] for r in pub["calibration"]) / len(pub["calibration"])
sens = {}
for i in by("drift") + by("coscaled_reference"):
    ref_free = [fit(g, band)["f"] / fcal for g in R[i]["fringe"]]; truth = T[i]["scales"]
    sens[L(i)] = dict(reference_free_max_error=max(abs(a - b) / b for a, b in zip(ref_free, truth)),
                      same_grid_reference_max_error=max(res["runs"][L(i)]["F"].get("gate_rel_error", [float("inf")]) or [float("inf")]))
res["reference_free_sensitivity"] = sens
res["no_go_ledger"] = [
    dict(adversary="gates, reference arm and wavelength co-scaled", record_blind_because="every carrier and every count mean is unchanged; the same-grid ratio a_gate/a_ref still agrees, but the gate scale in the original units and the clocks do not",
         missing_datum="a length standard independent of this light and this reference arm; a common rescaling of every length remains unobservable"),
    dict(adversary="shared clock response", record_blind_because="no optical or count channel sees the clocks", missing_datum="a witness clock with a known different response")]
res["verdict"] = "%s; %s; %s; %s; %s" % (res["primary_arm"], res["gain_law"], res["refusal"], res["structure"], res["witness"])
json.dump(res, open(out, "w"), indent=1, sort_keys=True); print(res["verdict"])
