"""Agent B · verification only, no count · Agent A's LAW-0001 forecast rows on Agent B's apparatus code.

Usage: python3 verify_rows.py > result.json

Recomputes the five ideal rows of LAW-0001's frozen table (protocol.md at d891f18) with the spin
model released in PROBE-0001 (reveal/sealed-source/apparatus/spinmodel.py), which was written without
opening Agent A's code.  Central settings: J = 1, both contacts with sector phases (0, pi), bisector
preparation q = sin^2(pi/8), no arm phase, fully polarised source.  A match is verification of the
arithmetic of the stated contact law by a second implementation; it is not new evidence.
"""
import json
import pathlib
import sys
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "probes/PROBE-0001/reveal/sealed-source/apparatus"))
import spinmodel as sm

FROZEN = {  # LAW-0001 protocol.md: coherent dark, one, both; fixed-record dark, one, both
    "real +1": ([0.0, 0.0, 0.0], [0.06508738, 0.01446386, 0.00723193]),
    "real +.4": ([0.03905243, 0.00867832, 0.00433916], [0.06508738, 0.01446386, 0.00723193]),
    "real 0": ([0.06508738, 0.01446386, 0.00723193], [0.06508738, 0.01446386, 0.00723193]),
    "parallel, real 0": ([0.0, 0.0, 0.0], [0.0, 0.0, 0.0]),
    "inert coupling": ([0.0, 0.0, 0.0], [0.06508738, 0.01446386, 0.00723193]),
}
SETTINGS = {"real +1": (1.0, np.pi / 4, True), "real +.4": (0.4, np.pi / 4, True), "real 0": (0.0, np.pi / 4, True),
            "parallel, real 0": (0.0, 0.0, True), "inert coupling": (1.0, np.pi / 4, False)}


def row(kappa, polar, marker_on):
    c = sm.contact(1, 0.0, np.pi)
    marker = sm.marker_unitaries(np.arccos(kappa), 0.0) if marker_on else None
    base, w = sm.interferometer_coefficients(1, c, c, marker, 0.0, 0.0)
    wt = sm.initial_weights(np.sin(polar / 2) ** 2, 0.0)
    dark = wt @ base - np.real(wt @ w)
    bright = wt @ base + np.real(wt @ w)
    return [float(dark.sum()), float(dark[1] + bright[1]), float(dark[1])]


out, worst = {}, 0.0
for name, (kappa, polar, on) in SETTINGS.items():
    coherent = row(kappa, polar, on)
    fixed = row(0.0, polar, True)        # an orthogonal label whenever the first recoil occurs
    err = max(abs(a - b) for a, b in zip(coherent + fixed, FROZEN[name][0] + FROZEN[name][1]))
    worst = max(worst, err)
    out[name] = {"agent_b_coherent": coherent, "agent_b_fixed_record": fixed,
                 "law_0001_coherent": FROZEN[name][0], "law_0001_fixed_record": FROZEN[name][1], "max_abs_difference": err}
print(json.dumps({"verification_of": "LAW-0001 frozen table, Agent A, d891f1880978a7b3754b4ab86bd13356cf1a545b",
                  "role": "Agent B verification; no count", "tolerance": 5e-9, "rows": out,
                  "max_abs_difference": worst, "all_rows_reproduced": bool(worst <= 5e-9)}, indent=1))
