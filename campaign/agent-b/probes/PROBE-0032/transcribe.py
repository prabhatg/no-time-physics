#!/usr/bin/env python3
"""PROBE-0032 · stage 2 helper.  Usage: python3 transcribe.py inputs/transcriptions.json inputs/admissions.json <out readings.json>
Builds the reading file for the frozen scorer from the transcriptions and the stage 1 graph.  Standard library only."""
import json, math, sys
t = json.load(open(sys.argv[1])); adm = json.load(open(sys.argv[2])); LN2 = math.log(2.0)
T8, s8 = t["uranium"]["half_life_238_y"]; lam238 = LN2 / T8
def lam(e):                                    # (value per year, relative standard uncertainty)
    if "half_life_Gy" in e: v, s = e["half_life_Gy"]; return LN2 / (v * 1e9), s / v
    v, s = e["lambda_per_y"]; return v, s / v
lab = {n: [dict(label=e["label"], ln_rho=math.log(lam(e)[0] / lam238), s=lam(e)[1]) for e in t["laboratory"][n]] for n in ("Rb87", "Lu176", "K40")}
pb, spb = t["laboratory"]["K40"][0]["beta_minus_probability"]
def half(x, cov): return x / 2 if cov == "two standard deviations" else x
def measure(m):
    if m["kind"] == "age_and_constant":
        a, sa = m["age_My"]; u, su = m["uranium_lead_age_My"]
        return math.log(m["constant_used_per_y"] * a / (lam238 * u)), math.hypot(half(sa, m["age_coverage"]) / a, su / u)
    if m["kind"] == "half_life_from_own_age_comparison":
        v, s = m["half_life_Gy"]; return math.log(LN2 / (v * 1e9) / lam238), s / v
    if m["kind"] == "branched_slope":
        sl, ss = m["slope"]; ss = half(ss, m["slope_coverage"]); u, su = m["uranium_lead_age_My"]; x = sl / pb; L = math.log(1 + x)
        dL = lambda rel: x * rel / (1 + x) / L
        return math.log(L / (lam238 * u * 1e6)), math.sqrt(dL(ss / sl) ** 2 + dL(spb / pb) ** 2 + (su / u) ** 2)
    raise SystemExit("unknown kind")
meta = {"Rb": ("Rb87", "beta/alpha"), "Lu": ("Lu176", "beta/alpha"), "K": ("K40", "beta/alpha")}; rows = []
for rid in adm["primary_graph"]["identity_rows"]:
    e = t["rows"][rid]; n, inter = meta[rid.split("/")[0]]; ms = []
    for m in e["measurements"]:
        y, s = measure(m); ms.append(dict(label=m["label"], lnR=y, s=s))
    if not ms: ms = [dict(label="not reached", lnR=None, s=None)]
    rows.append(dict(id=rid, nuclide=n, interaction=inter, object=rid.split("/")[1], epoch=e.get("epoch", "not assigned"), environment="terrestrial", role="primary",
                     laboratory={"Rb/Phalaborwa": "Bern, Münster spike", "Rb/Kovdor": "not read", "K/Phalaborwa": "Bern"}.get(rid, "not reached"), closure=dict(cls="C0"), measurements=ms))
out = dict(what="readings for the frozen scorer; built by transcribe.py from the transcriptions and the stage 1 graph", s_ln_U=s8 / T8, lab=lab, rows=rows, pairs_apart=adm["primary_graph"]["pairs_apart"], pair_correlation={})
json.dump(out, open(sys.argv[3], "w"), indent=1, ensure_ascii=False); print(len(rows), "rows;", sum(1 for r in rows if r["measurements"][0]["lnR"] is not None), "with a value")
