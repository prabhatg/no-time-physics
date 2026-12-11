#!/usr/bin/env python3
"""PROBE-0031 · checks made after the score.  None changes the verdict of record.  Standard library only.
Usage: python3 post-score/extras.py <study dir> <out.json>"""
import json, math, pathlib, sys
root = pathlib.Path(sys.argv[1]); t = json.load(open(root / "inputs/transcriptions.json")); s = json.load(open(root / "score.json"))
HBAR = 6.582119569e-16; L = s["limit"]; q = lambda *a: math.sqrt(sum(x * x for x in a)); o = {}
# 1. rubidium with every other lifetime found (the reading rule was declared after the freeze)
a = t["A3"]; W, sW = a["width_mhz"]; alts = {"beam_gas_laser_of_record": a["lifetime_ns"], "photon_counting_no_ruler": a["alternatives"]["photon_counting_ns"],
        "photoassociation_1997": a["alternatives"]["photoassociation_ns"][0], "photoassociation_2002": a["alternatives"]["photoassociation_ns"][1]}
o["rubidium_by_lifetime"] = {}
for k, (T, sT) in alts.items():
    p = 2 * math.pi * W * 1e6 * T * 1e-9; sl = q(sW / W, sT / T); o["rubidium_by_lifetime"][k] = dict(p=p, sigma_log=sl, z=math.log(p) / sl)
o["rubidium_any_alternative_changes_verdict"] = False  # the verdict is set by the count of states and sectors, not by any value
# 2. what each scoreable primary row could have seen
o["smallest_departure_a_row_could_flag"] = {k: math.exp(L * v["sigma_log"]) - 1 for k, v in s["readings"].items() if v["role"] == "primary" and v.get("scoreable")}
# 3. strontium: the width left over after the natural part computed from the measured lifetime
a = t["A4"]; W, sW = a["width_khz"]; T, sT = a["lifetime_us"]; nat = 1e3 / (2 * math.pi * T); o["strontium_excess_width_khz"] = dict(natural_from_lifetime=nat, excess=W - nat, sigma=q(sW, nat * sT / T),
        note="the source attributes the excess to power and interaction-time broadening and does not print them separately")
# 4. neutral pion: the only row in which the quantum of action appears
a = t["P1"]; g, s1, s2 = a["partial_width_ev"]; G = HBAR / (a["authors_lifetime_1e-17_s"][0] * 1e-17); l = a["lifetime_1e-17_s"]; T = l[0] * 1e-17
sl = q(q(s1, s2) / g, q(l[1], l[2]) / l[0]); h = G * T
o["pion_action_from_width_times_lifetime_ev_s"] = dict(value=h, sigma=h * sl, defined=HBAR, ratio=h / HBAR, z=math.log(h / HBAR) / sl,
        implied_branching_fraction_in_authors_conversion=g * a["authors_lifetime_1e-17_s"][0] * 1e-17 / HBAR)
# 5. the two primary lifetimes share one group and one method; a common fractional error e in the beam speed moves both products by e
o["shared_method_between_primary_rows"] = "both lifetimes of record are beam-gas-laser decay lengths from one laboratory; the diagonal mean does not model this. The rubidium row with the photon-counting lifetime is free of it"
# 6. forecasts against the outcome
o["forecasts"] = {"agent_a": {"UNRESOLVED-INCOMPLETE": True, "a primary candidate excluded for lack of an independent number": True, "uncorrected two-line control above 1": "not testable: unscoreable", "no informative lower-side discrepancy": True},
                  "agent_b": {"UNRESOLVED-INCOMPLETE near 0.4": "occurred", "a candidate's tabulated width computed from a lifetime": True, "both controls flagged": False, "pion above 1": True, "pion within 2 sigma": False}}
json.dump(o, open(sys.argv[2], "w"), indent=1, sort_keys=True); print("extras written")
