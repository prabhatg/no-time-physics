"""Independent structural checks on the prospective LAW-0025 forecast."""
import json
import math
import numpy as np
from scipy.stats import chi2

from model import distribution, draw_standards

data = json.load(open("forecast.json"))
assert len(data["ordered"]["labels"]) == 31
for model in ("ordered", "all_II", "all_III"):
    labels = data[model]["labels"]
    covariance = np.array(data[model]["covariance"])
    assert covariance.shape == (31, 31)
    assert np.linalg.eigvalsh(covariance).min() > 0
    assert labels.count("spin/M2/1/X/signed") == 1
weight = data["commissioned_II_fraction"]
assert 0.2 < weight["nominal"] < 0.8
assert weight["sigma"] > 0
assert abs(chi2.ppf(.99, 31) - 52.19139483319193) < 1e-12
commission = json.load(open("commissioning.json"))["third_return"][0]
arguments = distribution(draw_standards(False), commission)[4]
audit = json.load(open("apparatus/commissioning-audit.json"))["mechanics"]
for route_index, route in enumerate(("II", "III")):
    for harmonic in (1, 2):
        observed = math.hypot(*audit[route]["phase_coefficients_rad"][str(harmonic)])
        expected = arguments[harmonic][route_index, 0]
        assert abs(observed - expected) < 5e-9
print("PASS positive-definite forecast and independent phase integrals")
