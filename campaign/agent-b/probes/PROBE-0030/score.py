"""PROBE-0030 · the scorer.  Standard library only.  To be frozen before any age is transcribed.
Usage: python3 score.py <design.json> <readings.json> <score.json>

readings.json: {"meteoritic": {"t_gyr", "sigma_measurement_gyr", "sigma_half_lives_gyr"},
                "studies": [{"id", "group", "role", "zero_class", "variants": [{"label", "t_gyr", "sigma_gyr"}]}]}
role: "primary" (age left free, zero readable or declared undefined, no input chosen for agreement),
      "apart" (scored and reported, never in the verdict: a value selected by agreement with the meteorites, or an age
      inherited from them), "control".
A study's reading is the mean of its variants; its uncertainty adds the mean formal uncertainty, half the range of the
variants and the uncertainty of Delta.  f = (t + Delta - t_met) / t_met.  Studies are not combined for the verdict."""
import json, math, sys


def study_reading(s, design, borrowed):
    v = [x for x in s.get("variants", []) if x.get("t_gyr") is not None]
    if not v: return None
    t = sum(x["t_gyr"] for x in v) / len(v)
    sig = [x["sigma_gyr"] for x in v if x.get("sigma_gyr") is not None]
    formal = sum(sig) / len(sig) if len(sig) == len(v) else None
    half = (max(x["t_gyr"] for x in v) - min(x["t_gyr"] for x in v)) / 2.0 if len(v) > 1 else borrowed
    d, sd = design["delta_myr"][s["zero_class"]]
    return dict(t=t, formal=formal, half_range=half, n_variants=len(v), delta=d / 1000.0, sigma_delta=sd / 1000.0)


def score(design, data):
    L = design["limit"]; m = data["meteoritic"]; tm = m.get("t_gyr")
    sm = math.hypot(m["sigma_measurement_gyr"], m["sigma_half_lives_gyr"]) if tm is not None and m.get("sigma_measurement_gyr") is not None and m.get("sigma_half_lives_gyr") is not None else None
    studies = data["studies"]
    multi = [(max(x["t_gyr"] for x in s["variants"]) - min(x["t_gyr"] for x in s["variants"])) / 2.0 for s in studies
             if s.get("role") == "primary" and len([x for x in s.get("variants", []) if x.get("t_gyr") is not None]) > 1]
    borrowed = max(multi) if multi else None
    out = dict(limit=L, registered=len(studies), borrowed_half_range_gyr=borrowed, meteoritic=dict(t_gyr=tm, sigma_gyr=sm), studies={}); rows = []
    for s in studies:
        r = study_reading(s, design, borrowed); e = dict(group=s["group"], role=s.get("role", "primary"), zero_class=s["zero_class"], scoreable=False)
        if r is not None and tm is not None:
            e.update(t_gyr=r["t"], n_variants=r["n_variants"], formal_gyr=r["formal"], half_range_gyr=r["half_range"], delta_gyr=r["delta"])
            e["f"] = (r["t"] + r["delta"] - tm) / tm
            if r["formal"] is not None and r["half_range"] is not None and sm is not None:
                st = math.sqrt(r["formal"] ** 2 + r["half_range"] ** 2 + r["sigma_delta"] ** 2)
                e["sigma_f"] = math.hypot(st, sm * (r["t"] + r["delta"]) / tm) / tm
                e["z"] = e["f"] / e["sigma_f"]; e["reach"] = L * e["sigma_f"]; e["beyond"] = abs(e["z"]) > L; e["scoreable"] = True
                e["z_with_formal_uncertainty_only"] = e["f"] / (math.hypot(r["formal"], sm) / tm)
        out["studies"][s["id"]] = e; rows.append(dict(e, id=s["id"]))
    prim = [r for r in rows if r["role"] == "primary"]; ok = [r for r in prim if r["scoreable"]]; groups = sorted({r["group"] for r in ok})
    beyond = [r["id"] for r in ok if r["beyond"]]
    best = min((r["reach"] for r in ok), default=None)
    if len(ok) < design["minimum_scoreable_primary_studies"] or len(groups) < design["minimum_groups"] or sm is None:
        verdict = "UNRESOLVED-INCOMPLETE: %d scoreable primary studies from %d groups%s" % (len(ok), len(groups), "" if sm is not None else "; no scoreable meteoritic age")
    elif beyond: verdict = "FAIL-TRANSFER: %d of %d primary studies beyond the limit" % (len(beyond), len(ok))
    elif best > design["insensitive_if_best_reach_exceeds"]: verdict = "UNRESOLVED-INSENSITIVE: the most precise study reaches only %.1f%%" % (100 * best)
    else: verdict = "PASS: none of %d scoreable primary studies beyond the limit; the most precise reaches %.1f%%" % (len(ok), 100 * best)
    out.update(verdict=verdict, primary_registered=len(prim), primary_scoreable=len(ok), unscoreable=[r["id"] for r in prim if not r["scoreable"]], groups=groups, beyond=beyond, best_reach=best)
    if len(ok) >= 2:
        w = [1 / r["sigma_f"] ** 2 for r in ok]; mean = sum(wi * r["f"] for wi, r in zip(w, ok)) / sum(w); chi2 = sum(((r["f"] - 0.0) / r["sigma_f"]) ** 2 for r in ok)
        out["common"] = dict(f=mean, sigma=1 / math.sqrt(sum(w)), chi2_about_the_claim=chi2, dof=len(ok), descriptive_only=True)
        out["too_consistent"] = len(ok) >= 3 and chi2 < design["too_consistent_chi2_per_dof"] * len(ok)
        out["formal_only_would_flag"] = [r["id"] for r in ok if abs(r["z_with_formal_uncertainty_only"]) > L]
    out["apart"] = {r["id"]: dict(f=r.get("f"), z=r.get("z")) for r in rows if r["role"] != "primary"}
    return out


if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); o = score(d, json.load(open(sys.argv[2]))); json.dump(o, open(sys.argv[3], "w"), indent=1, sort_keys=True); print(o["verdict"]); print("common:", o.get("common"))
