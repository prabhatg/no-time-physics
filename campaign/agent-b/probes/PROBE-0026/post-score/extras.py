"""Agent B · PROBE-0026 · after the score, exploratory.  Standard library only.

Usage: python3 extras.py ../inputs/register.json ../inputs/readings.json ../score.json OUT.json

Nothing here changes the registered score.  (1) Readings seen during transcription that were not registered, scored
the same way.  (2) Rabe's reading with its uncertainty taken as printed, since one source calls it a standard error.
(3) The calibration against today's defined astronomical unit.  (4) How the primary readings sit among themselves:
chi-square about their own mean, and the factor by which their stated uncertainties would have to grow to make that
chi-square equal its degrees of freedom.  (5) What each model's joint score is made of.
"""
import json, math, sys
reg, rd, sc = (json.load(open(p)) for p in sys.argv[1:4])
pi0, spi, lim = sc["prediction"]["parallax_arcsec"], sc["prediction"]["sigma_parallax_arcsec"], sc["limit"]
tau0, s0 = sc["prediction"]["light_seconds"], sc["prediction"]["sigma_light_seconds"]
z = lambda v, u: (v - pi0) / math.hypot(u, spi)
extras = {"Spencer Jones, Moon's orbit from Cape occultations, by 1925 (gravitational, unlabelled)": [8.805, 0.005],
          "Spencer Jones, revision of Newcomb's occultation memoir, 1929 (unlabelled)": [8.796, 0.004],
          "Jodrell Bank 1959 radar claim, later not confirmed (unlabelled)": [8.8020, 0.0005],
          "Rabe 1950 with the uncertainty as printed, not as a probable error": [8.7984, 0.0004]}
out = {"lane": "PROBE-0026", "kind": "exploratory, after the single score; not part of the verdict",
       "not_registered_or_alternative": {k: {"value": v, "u_as_printed": u, "z": round(z(v, u), 3), "beyond": abs(z(v, u)) > lim} for k, (v, u) in extras.items()}}
au_m, c = 149597870700.0, 299792458.0
out["calibration_against_the_defined_astronomical_unit"] = {"defined_au_m": au_m, "light_seconds": au_m / c, "calibration_minus_defined_light_seconds": tau0 - au_m / c,
                                                            "z": (tau0 - au_m / c) / s0, "note": "the astronomical unit was fixed at 149 597 870 700 m in 2012; the 1961 calibration is within its own uncertainty of it"}
prim = {i: r for i, r in sc["held_out"].items() if r["class"] in ("T", "D")}
w = {i: r["sigma"] ** -2 for i, r in prim.items()}
mean = sum(w[i] * prim[i]["value"] for i in prim) / sum(w.values())
chi = sum(w[i] * (prim[i]["value"] - mean) ** 2 for i in prim)
out["primary_readings_among_themselves"] = {"readings": len(prim), "inverse_variance_mean": mean, "chi_square_about_it": chi, "degrees_of_freedom": len(prim) - 1,
                                             "factor_on_stated_uncertainties_for_chi_square_equal_to_dof": math.sqrt(chi / (len(prim) - 1)),
                                             "chi_square_about_the_radar_prediction": sum(w[i] * (prim[i]["value"] - pi0) ** 2 for i in prim),
                                             "note": "treats readings of one campaign as independent, which they are not"}
tri = {i: r for i, r in prim.items() if r["class"] == "T"}
out["triangulation_fractional_distance_differences_from_radar"] = {i: tri[i]["prediction"] / tri[i]["value"] - 1.0 for i in tri}
rv = sc["rival_R1"]
ids = rv["held_out"]
out["joint_score_anatomy"] = {"held_out": ids, "rival_parallax": rv["parallax"], "rival_calibration_sigma": rv["sigma"], "candidate_prediction_sigma": spi,
                              "weighted_mean_of_the_held_out_readings": sum(w[i] * prim[i]["value"] for i in ids) / sum(w[i] for i in ids),
                              "shift_of_rival_calibration_needed_in_its_sigmas": (sum(w[i] * prim[i]["value"] for i in ids) / sum(w[i] for i in ids) - rv["parallax"]) / rv["sigma"],
                              "note": "the rival's calibration uncertainty is forty times the candidate's; the joint score lets one shared shift of that calibration absorb tension common to all readings, the marginal sum does not"}
json.dump(out, open(sys.argv[4], "w"), indent=1, sort_keys=True); open(sys.argv[4], "a").write("\n")
print(json.dumps(out, indent=1)[:2600])
