"""PROBE-0030 · the scorer.  Standard library only.  To be frozen before any age is transcribed.
Usage: python3 score.py <design.json> <readings.json> <score.json>

readings.json: {"meteoritic": {"t_gyr", "sigma_measurement_gyr", "sigma_half_lives_gyr"},
                "studies": [{"id", "group", "role", "zero_class", "variants": [{"label", "t_gyr", "sigma_gyr"}]}]}
role: "primary" (age left free, zero readable or declared undefined, no input chosen for agreement),
      "apart" (scored and reported, never in the verdict), "control".
Every admitted variant is scored on its own formal uncertainty: f_v = (t_v + Delta - t_met) / t_met, z_v = f_v / sigma_v.
A study's variants are a bounded model set, not a random sample (Agent A's review): the study is robustly outside only if
it has two or more variants and all lie beyond the limit on one side, robustly inside only if all lie inside, otherwise
model-unresolved.  A mean with half the range of the variants is reported as a sensitivity summary under four conventions
and never decides the verdict.  Studies are not combined."""
import json, math, sys


def score(design, data):
    L = design["limit"]; m = data["meteoritic"]; tm = m.get("t_gyr")
    sm = math.hypot(m["sigma_measurement_gyr"], m["sigma_half_lives_gyr"]) if tm is not None and m.get("sigma_measurement_gyr") is not None and m.get("sigma_half_lives_gyr") is not None else None
    out = dict(limit=L, registered=len(data["studies"]), meteoritic=dict(t_gyr=tm, sigma_gyr=sm), studies={}); rows = []
    for s in data["studies"]:
        d, sd = (x / 1000.0 for x in design["delta_myr"][s["zero_class"]]); V = []
        for x in s.get("variants", []):
            if x.get("t_gyr") is None or tm is None: continue
            f = (x["t_gyr"] + d - tm) / tm; e = dict(label=x["label"], t_gyr=x["t_gyr"], f=f)
            if x.get("sigma_gyr") is not None and sm is not None:
                e["sigma_f"] = math.sqrt(x["sigma_gyr"] ** 2 + sd ** 2 + (sm * (x["t_gyr"] + d) / tm) ** 2) / tm; e["z"] = f / e["sigma_f"]
            V.append(e)
        scored = [v for v in V if "z" in v]; e = dict(group=s["group"], role=s.get("role", "primary"), zero_class=s["zero_class"], variants=V, n_variants=len(V), scoreable=bool(V) and len(scored) == len(V))
        if e["scoreable"]:
            side = {(v["z"] > L) - (v["z"] < -L) for v in scored}
            e["state"] = "inside" if side == {0} else "outside" if (len(scored) > 1 and len(side) == 1) else "model-unresolved"
            e["z_range"] = [min(v["z"] for v in scored), max(v["z"] for v in scored)]
            lo = min(v["f"] - L * v["sigma_f"] for v in scored); hi = max(v["f"] + L * v["sigma_f"] for v in scored)
            e["envelope"] = [lo, hi]; e["reach"] = (hi - lo) / 2.0 if len(scored) > 1 else None
            fbar = sum(v["f"] for v in scored) / len(scored); formal = sum(v["sigma_f"] for v in scored) / len(scored)
            H = (max(v["f"] for v in scored) - min(v["f"] for v in scored)) / 2.0
            e["summary"] = dict(f_mean=fbar, H=H, z_formal_only=fbar / formal, z_with_H_over_root3=fbar / math.hypot(formal, H / math.sqrt(3)), z_with_H=fbar / math.hypot(formal, H),
                                raw_envelope_of_f=[min(v["f"] for v in scored), max(v["f"] for v in scored)], convention="sensitivity summary only; never the verdict")
        out["studies"][s["id"]] = e; rows.append(dict(e, id=s["id"]))
    prim = [r for r in rows if r["role"] == "primary"]; ok = [r for r in prim if r["scoreable"]]; groups = sorted({r["group"] for r in ok})
    outside = [r["id"] for r in ok if r["state"] == "outside"]; unresolved = [r["id"] for r in ok if r["state"] == "model-unresolved"]
    reaches = [r["reach"] for r in ok if r["reach"] is not None]; best = min(reaches) if reaches else None
    if len(ok) < design["minimum_scoreable_primary_studies"] or len(groups) < design["minimum_groups"] or sm is None:
        verdict = "UNRESOLVED-INCOMPLETE: %d scoreable primary studies from %d groups%s" % (len(ok), len(groups), "" if sm is not None else "; no scoreable meteoritic age")
    elif outside: verdict = "FAIL-TRANSFER: %d of %d primary studies robustly outside (every variant beyond the limit on one side)" % (len(outside), len(ok))
    elif unresolved: verdict = "UNRESOLVED-MODEL: %d of %d primary studies neither robustly inside nor outside" % (len(unresolved), len(ok))
    elif best is None or best > design["insensitive_if_best_reach_exceeds"]: verdict = "UNRESOLVED-INSENSITIVE: " + ("no study with two or more variants" if best is None else "the tightest variant envelope reaches only %.1f%%" % (100 * best))
    else: verdict = "PASS: all %d scoreable primary studies robustly inside; the tightest variant envelope reaches %.1f%%" % (len(ok), 100 * best)
    out.update(verdict=verdict, primary_registered=len(prim), primary_scoreable=len(ok), unscoreable=[r["id"] for r in prim if not r["scoreable"]], groups=groups, robustly_outside=outside, model_unresolved=unresolved, best_reach=best)
    allv = [v for r in ok for v in r["variants"]]
    if len(allv) >= 3:
        chi2 = sum(v["z"] ** 2 for v in allv); out["too_consistent"] = chi2 < design["too_consistent_chi2_per_dof"] * len(allv); out["chi2_of_variants_about_the_claim"] = [chi2, len(allv)]
    out["apart"] = {r["id"]: dict(state=r.get("state"), z_range=r.get("z_range")) for r in rows if r["role"] != "primary"}
    return out


if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); o = score(d, json.load(open(sys.argv[2]))); json.dump(o, open(sys.argv[3], "w"), indent=1, sort_keys=True); print(o["verdict"])
