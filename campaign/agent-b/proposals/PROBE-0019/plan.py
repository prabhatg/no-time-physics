"""Agent B · PROBE-0019 · planning calculation for an acquisition-ready proposal.  Standard library only.

Usage: python3 plan.py settings.json planning.json

Two transportable clocks of unlike species A and B are compared side by side at the bottom, at the top and again at
the bottom.  r is the fractional value of the local ratio nu_A/nu_B.  The contrast is

    C = r(top) - [r(bottom, first) + r(bottom, second)] / 2 .

If the height response of species i is k_i times the surveyed g*dh/c^2, then C = (k_A - k_B) * g*dh/c^2.
With an uncertainty u per station visit that is not shared between visits, sigma_C = u * sqrt(3/2).
"""
import json, sys

s = json.load(open(sys.argv[1]))
g, c, Z = s["g_m_per_s2"], s["c_m_per_s"], s["two_sided_99"]
per_m = g / c ** 2
FACTOR = 1.5 ** 0.5
out = {"study": "PROBE-0019", "kind": "planning calculation, no observation", "fractional_shift_per_metre": per_m, "sigma_C_over_u": FACTOR, "stations": {}}
for name, st in s["stations"].items():
    shift = per_m * st["height_difference_m"]
    row = {"height_difference_m": st["height_difference_m"], "g_dh_over_c2": shift, "half_response_contrast": 0.5 * shift, "cases": {},
           "contrast_from_a_potential_coupled_difference_of_1e-6": 1e-6 * shift}
    for label, case in s["ratio_uncertainty_per_station"].items():
        sc = case["value"] * FACTOR
        sk = sc / shift
        row["cases"][label] = {"sigma_C": sc, "sigma_species_difference": sk, "bound_99": Z * sk, "half_response_in_sigma": 0.5 / sk,
                               "improvement_on_B180_aluminium": s["references_on_main"]["aluminium_response_B180"]["u"] / sk}
    row["u_needed"] = {"%g" % t: t * shift / FACTOR for t in s["targets_for_sigma_of_species_difference"]}
    out["stations"][name] = row
out["smallest_lift_excluding_half_response_at_5_sigma_m"] = {label: 5 * case["value"] * FACTOR / (0.5 * per_m) for label, case in s["ratio_uncertainty_per_station"].items()}
out["reproducibility_gate_bottom_minus_bottom"] = {label: Z * 2 ** 0.5 * case["value"] for label, case in s["ratio_uncertainty_per_station"].items()}
out["local_height_offset_change_for_1e-18_m"] = 1e-18 / per_m
target, up = s["statistical_target_per_station"], s["up_time_fraction"]
out["averaging"] = {name: {"common_up_time_h_per_visit": (v["value"] / target) ** 2 / 3600, "wall_clock_days_per_visit": (v["value"] / target) ** 2 / 3600 / 24 / up,
                           "wall_clock_days_three_visits": 3 * (v["value"] / target) ** 2 / 3600 / 24 / up} for name, v in s["comparison_instability_at_1s"].items()}
json.dump(out, open(sys.argv[2], "w"), indent=1)
open(sys.argv[2], "a").write("\n")
for name, row in out["stations"].items():
    print(name, "shift %.3e" % row["g_dh_over_c2"], {k: "%.2e" % v["sigma_species_difference"] for k, v in row["cases"].items()}, {k: "%.1e" % v for k, v in row["u_needed"].items()})
print("lift for half response at 5 sigma (m):", {k: round(v, 3) for k, v in out["smallest_lift_excluding_half_response_at_5_sigma_m"].items()})
print("averaging:", {k: {a: round(b, 1) for a, b in v.items()} for k, v in out["averaging"].items()})
print("potential-coupled 1e-6 at the summit: %.2e" % out["stations"]["mountain summit, 2650 m"]["contrast_from_a_potential_coupled_difference_of_1e-6"], "| 1e-18 per", round(out["local_height_offset_change_for_1e-18_m"] * 100, 2), "cm")
