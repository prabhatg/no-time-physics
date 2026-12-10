"""Agent B · PROBE-0026 · registered scorer.  Standard library only.

Usage: python3 score.py inputs/register.json READINGS.json OUT.json

Candidate: the Earth-Sun distance is one length.  Calibrated on one radar apparatus as an echo delay tau0 +- sigma0
(light-seconds for one astronomical unit), it predicts
  class R (other radar apparatus):  tau = tau0, in light-seconds;
  every other class:                the solar parallax  pi0 = arcsin(a / (tau0 c)),  in seconds of arc,
with two inputs: c (speed of light) and a (the Earth's equatorial radius).  The primary radius is one named
pre-satellite ellipsoid, taken as a conventional external length with no uncertainty of its own.

READINGS.json = {"held_out": [{"id", "value", "u", "u_kind", "source", "secondary"} ...], "control": {...}}
  class R: "value" and "u" in light-seconds, or "value_km", "u_km" and "c_used_km_per_s" (the speed its authors used),
  from which the light-time is recovered.  Other classes: seconds of arc.
  u_kind: "probable error" (divided by 0.6745), "standard" or "unlabelled" (both taken as printed).
A registered reading that is absent, or has no uncertainty, is "not read" and stays in the denominator.

z_i = (reading - prediction) / sqrt(sigma_i^2 + sigma_prediction^2), against the fixed registered limit.

PRIMARY VERDICT, classes T (triangulation) and D (gravitational) only:
  PASS             no primary reading beyond the limit and at least three primary readings scored;
  FAIL-TRANSFER    at least one primary reading beyond; counts for T and for D are given separately;
  UNRESOLVED-INCOMPLETE  none beyond and fewer than three scored.
The control (a radar claim later withdrawn) is scored like a class R reading and must lie beyond the limit; if it is
read and does not, the verdict is NO-CALL.
Reported apart from the verdict: class R (reproducibility of the hardware), class V (velocity-based) and class S (probe).

Rival R1, echo delay is not geometric distance: every primary instrument reads the parallax of the registered best
triangulation, pi_T +- sigma_T, whatever radar says.  Both models are given the joint Gaussian log predictive density
of the OTHER scored primary readings (each model's calibration error is common to all of them: covariance diagonal
plus a constant), with the marginal sum beside it.  D = candidate minus rival: "disfavoured" above ln 100,
"favoured over the candidate" below -ln 100, else "not separated".

Beside the verdict, registered: unlabelled uncertainties widened as if probable errors; a grid of named radii; a shared
radius uncertainty; readings grouped by campaign, with each campaign left out in turn; for each triangulation reading
the Earth radius it implies at the radar distance.
"""
import json, math, sys

ARCSEC = 180.0 * 3600.0 / math.pi
PE = 0.6745
PRIMARY = ("T", "D")


def sigma_of(u, kind, widen):
    return u / PE if kind == "probable error" or (widen and kind == "unlabelled") else u


def joint_logpdf(res, var, common):
    """Gaussian log density of residuals with covariance diag(var) + common * ones."""
    n = len(res)
    s1 = sum(1.0 / v for v in var); sr = sum(r / v for r, v in zip(res, var)); q = sum(r * r / v for r, v in zip(res, var))
    return -0.5 * (n * math.log(2 * math.pi) + sum(math.log(v) for v in var) + math.log(1.0 + common * s1) + q - common * sr * sr / (1.0 + common * s1))


def standing(d):
    return "favoured over the candidate" if d < -math.log(100) else "disfavoured" if d > math.log(100) else "not separated"


def has_u(h):
    return h.get("u") not in (None, "") or h.get("u_km") not in (None, "")


def evaluate(reg, readings, widen=False, radius=None, u_radius=0.0, drop_campaign=None):
    cal, inp, lim = reg["calibration"], reg["inputs"], float(reg["limit"])
    tau0 = float(cal["light_seconds"]); s0 = sigma_of(float(cal["u_light_seconds"]), cal["u_kind"], widen)
    c, a = float(inp["c_km_per_s"]), float(radius if radius is not None else inp["primary_radius_km"])
    pi0 = math.asin(a / (tau0 * c)) * ARCSEC
    spi = pi0 * math.hypot(s0 / tau0, u_radius / a)
    src = {s["id"]: s for s in reg["held_out_sources"] if s.get("campaign") != drop_campaign or drop_campaign is None}
    got = {h["id"]: h for h in readings.get("held_out", [])}
    assert set(got) <= {s["id"] for s in reg["held_out_sources"]}, "a reading is not in the register"

    def one(h, klass):
        if klass == "R":
            if h.get("value") not in (None, ""):
                v, u = float(h["value"]), float(h["u"])
            else:
                cu = float(h["c_used_km_per_s"]); v, u = float(h["value_km"]) / cu, float(h["u_km"]) / cu
            pred, spred = tau0, s0
        else:
            v, u = float(h["value"]), float(h["u"]); pred, spred = pi0, spi
        sg = sigma_of(u, h.get("u_kind", "unlabelled"), widen)
        return {"value": v, "sigma": sg, "prediction": pred, "sigma_prediction": spred, "z": (v - pred) / math.hypot(sg, spred)}

    rows, not_read = {}, []
    for i, s in src.items():
        if i in got and has_u(got[i]):
            r = one(got[i], s["class"])
            r.update({"class": s["class"], "campaign": s["campaign"], "beyond": abs(r["z"]) > lim, "u_kind": got[i].get("u_kind", "unlabelled"), "secondary": bool(got[i].get("secondary"))})
            if s["class"] == "T":
                r["implied_earth_radius_km"] = math.sin(r["value"] / ARCSEC) * tau0 * c
                r["implied_radius_minus_primary_km"] = r["implied_earth_radius_km"] - a
            rows[i] = r
        else:
            g = got.get(i, {})
            not_read.append({"id": i, "class": s["class"], "value_printed_without_uncertainty": g.get("value") or g.get("value_km"), "note": g.get("note")})
    control = None
    if readings.get("control") and has_u(readings["control"]):
        control = one(readings["control"], "R"); control["flagged"] = abs(control["z"]) > lim
    prim = [i for i in rows if rows[i]["class"] in PRIMARY]
    beyond = [i for i in prim if rows[i]["beyond"]]
    nt, nd = sum(rows[i]["class"] == "T" for i in beyond), sum(rows[i]["class"] == "D" for i in beyond)
    if control is not None and not control["flagged"]:
        verdict = "NO-CALL: the control that must be flagged lies within the limit"
    elif beyond:
        verdict = "FAIL-TRANSFER: %d of %d scored primary readings beyond the limit (triangulation %d, gravitational %d)" % (len(beyond), len(prim), nt, nd)
    elif len(prim) < 3:
        verdict = "UNRESOLVED-INCOMPLETE: none beyond the limit, %d primary readings scored, three needed" % len(prim)
    else:
        verdict = "PASS: all %d scored primary readings within the limit" % len(prim)
    apart = {}
    for k in ("R", "V", "S"):
        ids = [i for i in rows if rows[i]["class"] == k]
        apart[k] = {"registered": sum(s["class"] == k for s in src.values()), "scored": len(ids), "beyond": [i for i in ids if rows[i]["beyond"]]}
    camps = {}
    for i in prim:
        camps.setdefault(rows[i]["campaign"], []).append(i)
    rid = reg["rival_R1"]["calibration_reading"]
    rival = {"calibration_reading": rid, "read": rid in rows}
    if rid in rows:
        pt, st = rows[rid]["value"], rows[rid]["sigma"]
        ids = [i for i in prim if i != rid]
        rz = {i: (rows[i]["value"] - pt) / math.hypot(rows[i]["sigma"], st) for i in ids}
        var = [rows[i]["sigma"] ** 2 for i in ids]
        lc = joint_logpdf([rows[i]["value"] - pi0 for i in ids], var, spi ** 2) if ids else 0.0
        lr = joint_logpdf([rows[i]["value"] - pt for i in ids], var, st ** 2) if ids else 0.0
        mc = sum(-0.5 * (math.log(2 * math.pi * (v + spi ** 2)) + (rows[i]["value"] - pi0) ** 2 / (v + spi ** 2)) for i, v in zip(ids, var))
        mr = sum(-0.5 * (math.log(2 * math.pi * (v + st ** 2)) + (rows[i]["value"] - pt) ** 2 / (v + st ** 2)) for i, v in zip(ids, var))
        rival.update({"parallax": pt, "sigma": st, "implied_echo_distance_over_triangulated_minus_one": pt / pi0 - 1.0, "held_out": ids, "z": rz,
                      "beyond": [i for i in ids if abs(rz[i]) > lim],
                      "joint_log_density": {"candidate": lc, "rival": lr, "candidate_minus_rival": lc - lr}, "standing": standing(lc - lr),
                      "marginal_sum_log_density": {"candidate": mc, "rival": mr, "candidate_minus_rival": mc - mr}, "standing_from_marginal_sum": standing(mc - mr)})
    classes = {}
    for k in sorted({s["class"] for s in src.values()}):
        ids = [i for i in rows if rows[i]["class"] == k]
        classes[k] = {"scored": len(ids), "registered": sum(s["class"] == k for s in src.values())}
        if ids:
            w = [rows[i]["sigma"] ** -2 for i in ids]
            mean = sum(wi * rows[i]["value"] for wi, i in zip(w, ids)) / sum(w); sd = sum(w) ** -0.5
            classes[k].update({"inverse_variance_mean": mean, "its_sigma": sd, "z_of_the_mean": (mean - rows[ids[0]]["prediction"]) / math.hypot(sd, rows[ids[0]]["sigma_prediction"]),
                               "chi_square_about_the_mean": sum(wi * (rows[i]["value"] - mean) ** 2 for wi, i in zip(w, ids)),
                               "note": "readings of one campaign are not independent; this mean treats them as if they were"})
    return {"verdict": verdict, "limit": lim, "registered": len(src), "scored": len(rows), "primary_scored": len(prim), "primary_beyond": beyond,
            "primary_beyond_triangulation": nt, "primary_beyond_gravitational": nd,
            "campaigns_with_a_primary_reading_beyond": sorted(k for k, v in camps.items() if any(rows[i]["beyond"] for i in v)), "primary_campaigns_scored": len(camps),
            "prediction": {"light_seconds": tau0, "sigma_light_seconds": s0, "au_km": tau0 * c, "earth_radius_km": a, "parallax_arcsec": pi0, "sigma_parallax_arcsec": spi,
                           "small_angle_value_minus_arcsin_arcsec": a / (tau0 * c) * ARCSEC - pi0},
            "held_out": rows, "not_read": not_read, "reported_apart_from_the_verdict": apart, "control": control, "rival_R1": rival, "by_class": classes}


def main():
    reg, readings = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
    out = evaluate(reg, readings)
    out.update({"lane": reg["lane"], "agent": "B", "units": "class R in light-seconds for one astronomical unit; other classes in seconds of arc", "sign": "reading minus prediction"})
    short = lambda e: {"verdict": e["verdict"], "primary_beyond": e["primary_beyond"], "parallax_arcsec": e["prediction"]["parallax_arcsec"],
                       "apart_beyond": {k: v["beyond"] for k, v in e["reported_apart_from_the_verdict"].items()},
                       "rival_standing": e["rival_R1"].get("standing"), "control_flagged": None if e["control"] is None else e["control"]["flagged"]}
    inp = reg["inputs"]
    sens = {"unlabelled_uncertainties_widened_as_probable_errors": short(evaluate(reg, readings, widen=True)),
            "radius_grid": {name: dict(short(evaluate(reg, readings, radius=float(v))), radius_km=float(v)) for name, v in inp["radius_grid_km"].items()},
            "shared_radius_uncertainty": dict(short(evaluate(reg, readings, u_radius=float(inp["shared_radius_uncertainty_scenario_km"]))), u_radius_km=float(inp["shared_radius_uncertainty_scenario_km"])),
            "leave_one_campaign_out": {}}
    for camp in sorted({s["campaign"] for s in reg["held_out_sources"] if s["class"] in PRIMARY}):
        sens["leave_one_campaign_out"][camp] = short(evaluate(reg, readings, drop_campaign=camp))
    out["sensitivity"] = sens
    json.dump(out, open(sys.argv[3], "w"), indent=1, sort_keys=True); open(sys.argv[3], "a").write("\n")
    print(out["verdict"], "| predicted parallax %.5f +- %.5f | control flagged: %s | rival: %s | apart beyond: %s" % (
        out["prediction"]["parallax_arcsec"], out["prediction"]["sigma_parallax_arcsec"], None if out["control"] is None else out["control"]["flagged"],
        out["rival_R1"].get("standing"), {k: len(v["beyond"]) for k, v in out["reported_apart_from_the_verdict"].items()}))


if __name__ == "__main__":
    main()
