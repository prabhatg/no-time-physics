#!/usr/bin/env python3
"""PROBE-0029 · checks made after the score.  None changes the verdict of record.  Standard library only.
Usage: python3 post-score/extras.py <study dir> <out.json>"""
import copy, json, math, pathlib, sys
root = pathlib.Path(sys.argv[1]); sys.path.insert(0, str(root)); import score as S
design = json.load(open(root / "design.json")); t = json.load(open(root / "inputs/transcriptions.json")); adm = json.load(open(root / "inputs/admissions.json"))
rec = json.load(open(root / "inputs/readings.json"))["rows"]; sec = json.load(open(root / "inputs/readings-programmed-exact.json"))["rows"]
b_rec = S.score(design, rec); b_sec = S.score(design, sec); o = {}; F = design["floors"]["B3"]["floor"]
o["verdicts"] = dict(of_record=b_rec["verdict"], programmed_quantities_exact=b_sec["verdict"])
o["dispositions"] = dict(registered=len(rec), primary=sorted(r["id"] for r in rec if r["role"] == "primary"), apart=sorted(r["id"] for r in rec if r["role"] != "primary"), devices_in_admissions=len(adm["devices"]))
# the squeezed ytterbium clock
a = t["A3"]; c, sc = a["instability_coefficient_at_1s"]; sql = a["projection_noise_coefficient_same_parameters"]; N, sN = a["atoms"]; Tc = a["cycle_s"]
ratio = (c / sql) ** 2; nu_yb = 5.18295836590864e14
o["A3"] = dict(B2_ratio_to_floor=ratio, in_decibels=10 * math.log10(ratio), paper_states_decibels=-4.4, is_the_square_of="measured coefficient over the paper's own projection-noise coefficient: the atom number cancels in u2 x M x q^2 when q is taken from that coefficient",
               B3_ratio_to_floor=ratio * N, with_350_atoms_B3_ratio=ratio * 350,
               q_from_coefficient=math.sqrt(Tc / N) / (math.pi * sql), q_from_programmed_ramsey_time=2 * nu_yb * a["ramsey_ms"] * 1e-3, q_agreement="the two agree to %.1f%%; the ytterbium frequency is recalled and flagged" % (100 * abs(math.sqrt(Tc / N) / (math.pi * sql) / (2 * nu_yb * a["ramsey_ms"] * 1e-3) - 1)),
               z_B2_programmed_exact=b_sec["rows"]["A3"]["floors"]["B2"]["z"], z_B3_programmed_exact=b_sec["rows"]["A3"]["floors"]["B3"]["z"],
               caution="the measured coefficient has the local oscillator's noise subtracted by the authors with a second interleaved sequence; the comparator coefficient is computed for unit contrast")
# the lattice-clock comparison
a = t["A2"]; c, sc = a["instability_coefficient"]; T = a["ramsey_s"]; Tc = T + a["dead_s"]; n1 = a["atoms_per_ensemble"]; nu = a["clock_frequency_hz_recalled"]
ideal_diff = math.sqrt(2 * Tc / n1) / (2 * math.pi * nu * T); r = b_rec["rows"]["A2"]["floors"]["B2"]["product"] / F
need = lambda s: math.log(r) / math.sqrt((2 * sc / c) ** 2 + s * s)
o["A2"] = dict(B2_ratio_to_floor_unscored=r, factors="4 (a difference of two ensembles, all probes counted) x %.2f (variance over the unit-contrast projection-noise value for these numbers)" % (r / 4),
               ideal_difference_coefficient_unit_contrast=ideal_diff, contrast_that_would_close_it=1 / math.sqrt(r / 4), contrast_from_26s_coherence_alone=math.exp(-T / 26.0),
               z_if_atom_number_had_10_percent=need(0.10), z_if_30_percent=need(0.30), largest_log_uncertainty_still_conclusive=math.sqrt((math.log(r) / design["limit"]) ** 2 - (2 * sc / c) ** 2),
               note="unscored under both readings because the atom number is a measured quantity printed without an uncertainty. The paper is said to describe its instability as in agreement with projection noise; the equation was garbled in the text read and the contrast is not printed, so the factor above is not interpreted")
# why rows did not score
o["why_rows_did_not_score"] = {"resource fixed by assuming the bound, or computed from a fit": ["A1b", "J1"], "stopping-time statistic, outside B1": ["R4", "J2"], "instability on a flicker floor": ["R2"],
    "a measured number without an uncertainty": ["A1", "A2", "R3"], "a per-shot sensitivity, not an instability at a span": ["A4"], "located, registered sourcing not met": ["L1", "E1"], "not found": ["J3", "F1"], "not reached (a fetch needs the owner's approval)": ["R1"]}
# forecast
p = dict(PASS=0.25, NO_SEPARATION=0.35, INCOMPLETE=0.35, FAIL=0.05); o["forecast_agent_b"] = dict(probabilities=p, outcome="INCOMPLETE", brier=sum((v - (k == "INCOMPLETE")) ** 2 for k, v in p.items()),
    items={"no row below a floor in its own domain": True, "B1 from B2 shown by a quartz or maser row": False, "squeezed row below the class constant by less than a factor of five": True, "at least two coherent rows apart because q came from the record": False,
           "every jump-class row at least ten times above 2": False, "the laser row not conclusive": True}, agent_a="sealed, unopened")
# exact controls restated (no data)
p9 = 0.9; o["controls_no_data"] = dict(ring_signed_current=3 * math.log(2), stepped_walk_p_0_9=4 * p9 * (1 - p9) * math.log(p9 / (1 - p9)) / (p9 - (1 - p9)))
json.dump(o, open(sys.argv[2], "w"), indent=1, sort_keys=True)
