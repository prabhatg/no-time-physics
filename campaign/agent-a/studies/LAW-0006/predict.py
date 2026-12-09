"""Exact on-axis four-cell weak-field response and full shared uncertainty."""
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
load = lambda name: json.loads((ROOT / name).read_text())
d = load("design.json")
src = load("source.json")
cal = d["calibration"]
gfit = sum(cal["inward_acceleration"]) / len(cal["inward_acceleration"]) * cal["distance"]**2 / cal["fixture_mass"]
models = ("resolved", "monopole_dipole", "leading_quadrupole")
cases = d["cases"]
states = ("paired", "shuffled")
v = np.array(sum([src[k]["means"] for k in states], []))
cov = np.zeros((8, 8))
for i, state in enumerate(states):
    cov[i*3:i*3+3, i*3:i*3+3] = src[state]["cov_mean"]
cov[6, 6] = cal["common_gain_relative_se"]**2
cov[7, 7] = cal["common_mark_se"]**2


def predict(model, source, gain_shift=0., radius_error=0.):
    out = []
    # One common additive probe-position zero offset in units of a; a is separately marked.
    for case in cases:
        i = states.index(case["routing"]) * 3 + (2 if case.get("signed_weight") else case["slot"] - 1)
        w = source[i]
        radius = case["r"] + radius_error
        signed = {"quarter": 1, "half": 0, "reverse_axes": -1}[case["turn"]]
        if model == "resolved":
            z = 2 * (1/(radius-1) + 1/(radius+1) - 2/math.hypot(radius, 1))
            a = 2 * (1/(radius-1)**2 + 1/(radius+1)**2 - 2*radius/(radius**2+1)**1.5)
        elif model == "leading_quadrupole":
            z, a = 6/radius**3, 18/radius**4
        else:
            z, a = 0., 0.
        out.extend([signed * w * k * (1 + gain_shift) for k in (z, a)])
    return np.array(out)


ref = d["apparatus"]
c = d["c"]
# Units tabulated: signed clock rate times c^4 a/(Gfit kBT),
# and signed acceleration times c^2 a²/(Gfit kBT).
digit = np.tile([ref["frequency_fraction_resolution"]*c**4/gfit,
                 ref["acceleration_resolution"]*c**2/gfit], len(cases))
output = {"G_from_fixture": gfit, "order": [c["id"] for c in cases], "models": {}}
for model in models:
    centre = predict(model, v)
    jac = np.zeros((len(centre), 8))
    for j in range(6):
        shifted = v.copy()
        shifted[j] += 1
        jac[:,j] = predict(model, shifted) - centre
    jac[:,6] = centre
    jac[:,7] = (predict(model, v, radius_error=1e-5) - predict(model, v, radius_error=-1e-5)) / 2e-5
    uncertainty = jac @ cov @ jac.T
    # Independent difference of two rounded channels in the static-source subtraction
    # receives a conservative platform/roundoff floor of ten complete readout bins.
    half = 4.5 * np.sqrt(np.maximum(0, np.diag(uncertainty))) + 10*digit
    output["models"][model] = {"mean": centre.tolist(), "cov": uncertainty.tolist(), "half": half.tolist()}
(ROOT / "forecasts.json").write_text(json.dumps(output, separators=(",", ":")) + "\n")
