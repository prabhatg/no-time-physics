#!/usr/bin/env python3
"""PROBE-0028 · after the single score.  Nothing here changes the verdict of record (score.json).
Usage: python3 post-score/extras.py <study dir> <out json>
Two lines were registered before any value of Zeeman's water was read (mapping-notes.md): the fit without it, and
with its uncertainties doubled.  Every other line is a post-score check, labelled as such."""
import copy, json, math, pathlib, sys
ROOT = pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "calibration"))
import score as S, index

design = json.load(open(ROOT / "design.json")); base = json.load(open(ROOT / "inputs" / "readings.json"))["readings"]
T = json.load(open(ROOT / "inputs" / "transcriptions.json"))


def brief(readings):
    r = S.score(design, readings); k = r.get("fits", {}).get("one_kappa") or {}
    return dict(verdict=r["verdict"], beyond=r["primary_beyond"], kappa=k.get("kappa"), sigma=k.get("sigma"), chi2=k.get("chi2"), dof=k.get("dof"),
                z={i: round(v["z"], 3) for i, v in r["readings"].items() if v.get("scoreable") and v.get("primary")})


def variant(fn):
    rd = copy.deepcopy(base); rd = fn(rd); return brief([x for x in rd if x is not None])


def edit(wid, **kw):
    def f(rd):
        for x in rd:
            if x["id"] == wid: x.update({k: (v(x) if callable(v) else v) for k, v in kw.items()})
        return rd
    return f


out = dict(of_record=brief(base))
reg = {}
reg["without_Zeeman_water"] = variant(lambda rd: [x for x in rd if not x["id"].startswith("F3")])
reg["Zeeman_water_uncertainties_doubled"] = variant(lambda rd: [dict(x, sigma_A=2 * x["sigma_A"]) if x["id"].startswith("F3") else x for x in rd])
out["registered_before_reading_Zeeman"] = reg
post = {}
# Zeeman by the other route: the frozen calibration's full coefficient times observed over his Lorentz shift
def other_route(rd):
    cols = T["F3"]["colours"]
    for x in rd:
        if x["id"].startswith("F3"):
            c = cols[int(x["id"].split("-")[1]) - 1]; A = S.A_model(S.coefficients(x))
            x["A_obs"] = A * c["observed"] / c["printed_lorentz"]; x["sigma_A"] = A * c["pe"] / c["printed_lorentz"]
    return rd
post["Zeeman_against_his_Lorentz_shift"] = variant(other_route)
post["flint_glass_plate_means_0.243_pm_0.006"] = variant(edit("R2", A_obs=0.718 * 0.243 / 0.242, sigma_A=0.718 * 0.006 / 0.242))
own = 0.78524; mean = sum(T["F1"]["observations"]) / 19
se = (sum((o - mean) ** 2 for o in T["F1"]["observations"]) / 18) ** 0.5 / 19 ** 0.5
post["Fizeau_factor_1.17_canal_range_1.11_to_1.23"] = variant(edit("F1", A_obs=own * mean / (0.2022 * 1.17), sigma_A=own * se / (0.2022 * 1.17), scale_sigma=(0.06 / math.sqrt(3)) / 1.17))
post["Fizeau_no_allowance_for_the_axis"] = variant(edit("F1", A_obs=own * mean / 0.2022, sigma_A=own * se / 0.2022))
post["Michelson_Morley_with_their_own_n2_from_0.437"] = variant(edit("F2", A_obs=0.434 / (1 - 0.437), sigma_A=0.02 / (1 - 0.437)))
d3 = next(x for x in base if x["id"] == "D3"); A = S.A_model(S.coefficients(d3))
post["ring_1977_at_the_authors_own_two_sigma"] = variant(edit("D3", A_obs=A * (0.54182 + 2 * 0.0002) / 0.54182))
post["ring_1977_if_the_index_was_unconverted_with_larger_dispersion"] = variant(edit("D3", A_obs=lambda x: x["A_obs"] * (1 - 2.7e-4)))
post["ring_1977_uncertainty_at_which_it_would_be_beyond"] = dict(note="printed rms 2e-4; the reading passes the limit of 3.291 if the true one-sigma is below %.3g" % (abs(0.5424 - 0.54182) / 3.291))
post["without_ring_1977"] = variant(lambda rd: [x for x in rd if x["id"] != "D3"])
post["without_both_rings"] = variant(lambda rd: [x for x in rd if x["id"] not in ("D2", "D3")])
post["only_readings_with_a_measured_speed_scale"] = variant(lambda rd: [x for x in rd if x["id"] != "F1"])
out["post_score"] = post
full = S.score(design, base)
out["forecasts"] = dict(
    agent_b=dict(PASS_if_complete=full["verdict"].startswith("PASS"), kappa_within_0_003=abs(full["fits"]["one_kappa"]["kappa"] - 1) < 0.003,
                 a_reading_rejects_no_dispersion=len(full["rejecting_no_dispersion"]) > 0,
                 free_speed_scales_interval_wider_than_0_1=full["fits"]["free_speed_scale_per_apparatus"]["sigma"] * design["limit"] > 0.1),
    agent_a=dict(PASS_given_four_usable_in_two_classes=full["verdict"].startswith("PASS"), kappa_within_0_005=abs(full["fits"]["one_kappa"]["kappa"] - 1) < 0.005,
                 at_least_one_rejects_no_dispersion=len(full["rejecting_no_dispersion"]) >= 1,
                 free_scale_removes_leverage=len(full["fits"]["free_speed_scale_per_apparatus"]["apparatus_without_leverage"]) >= 5))
k = full["fits"]["one_kappa"]
out["plain_numbers"] = dict(kappa=k["kappa"], sigma=k["sigma"], kappa_minus_1_in_sigma=(k["kappa"] - 1) / k["sigma"], interval_at_the_limit=k["supported_interval"],
                            closest_reading="D3", closest_z=full["readings"]["D3"]["z"], family_limit=full["family_limit"],
                            scoreable=full["primary_scoreable"], registered_primary=full["primary_registered"], unscoreable=full["unscoreable"],
                            g_at_kappa_1=full["fits"]["one_g_at_kappa_1"], liquid=full["fits"]["kappa_per_material_class"]["classes"]["liquid"],
                            glass=full["fits"]["kappa_per_material_class"]["classes"]["glass"])
json.dump(out, open(sys.argv[2], "w"), indent=1, sort_keys=True); open(sys.argv[2], "a").write("\n")
for name, grp in (("registered", reg), ("post-score", post)):
    for kk, v in grp.items():
        if "verdict" in v: print("%-11s %-62s %-28s kappa=%.5f +- %.5f" % (name, kk, v["verdict"][:28], v["kappa"], v["sigma"]))
print("forecasts", out["forecasts"])
