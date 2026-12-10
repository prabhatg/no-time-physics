"""Generate a synthetic qualification packet and test disqualifying changes."""
import copy
import json

import numpy as np

from qualify import KEYS, ORDER, assess

cov = np.diag(np.square([75, 75, 1e-4, 1e-4, 2e-4, 2e-4]))
cov[0, 1] = cov[1, 0] = 25**2
fixture = {
    "mode": "synthetic",
    "calibration": {"F_A_Hz": 14350000, "q_A": .34, "q_C": .80, "a_A": .0011, "a_C": .0011},
    "covariance_order": ORDER,
    "covariance": cov.tolist(),
    "qualification_points": [
        {"setting": s, "offset_khz": f, "bounded_motion": True,
         "three_modes_identified": True, "record": f"synthetic:{s}/{f}"}
        for s, f in sorted(KEYS)],
    "bias_hz": {"transverse": 35, "curvature": 15, "rf_drift": 20,
                "reference": 15, "polarizability": 15},
    "evidence": dict.fromkeys(["axis_survey", "rf_dc_calibration", "covariance_basis",
                               "bias_basis", "escrow_receipt"], "synthetic:fixture"),
}
result = assess(fixture)
assert result["status"] == "REHEARSAL_PASS"
assert abs(result["models"]["full"]["contrast_hz"] + 171335.195) < .001
assert abs(result["models"]["two_harmonic"]["contrast_hz"] + 170314.261) < .001

missing = copy.deepcopy(fixture)
missing["qualification_points"].pop()
assert assess(missing)["status"] == "REHEARSAL_BLOCKED"

noisy = copy.deepcopy(fixture)
noisy["covariance"][1][1] = 200**2
assert assess(noisy)["status"] == "REHEARSAL_BLOCKED"

overlap = copy.deepcopy(fixture)
overlap["calibration"]["q_C"] = .75
overlap["covariance"][1][1] = 115**2
overlap_result = assess(overlap)
assert overlap_result["gates"]["sigma_at_most_150_hz"]
assert not overlap_result["gates"]["intervals_disjoint"]
assert overlap_result["status"] == "REHEARSAL_BLOCKED"

indefinite = copy.deepcopy(fixture)
indefinite["covariance"][0][1] = indefinite["covariance"][1][0] = 6000
try:
    assess(indefinite)
except ValueError as exc:
    assert "positive semidefinite" in str(exc)
else:
    raise AssertionError("indefinite covariance accepted")

print(json.dumps({"fixture": fixture, "nominal_result": result,
                  "negative_controls": ["missing scan point", "excess variance",
                                        "overlap within the individual uncertainty limits",
                                        "indefinite covariance"]}, indent=2))
