"""Exploratory refit and model-specific error propagation following the registered score."""
import csv
import math
from common import Path, json, kfit, write

calibration = json.loads(Path("calibration.json").read_text())
ratio = calibration["surface_cycles"] / calibration["infinity_cycles"]
k_linear = (1 / ratio - 1) / calibration["known_mass_over_areal_radius"]
with open("instrument.csv") as f:
    data = list(csv.DictReader(f))
results = []
for record in data:
    s, x, obs = record["key"].split("/")
    c = k_linear * float(s)
    prediction = c if obs == "surface_z" else 6 * math.pi * c / float(x)
    error = abs(prediction - float(record["real"]))
    results.append(dict(key=record["key"], world=record["world"], k_linear=k_linear,
                        prediction=prediction, error=error, passed=int(error < .001)))
write("rival-refit.csv", results)

s = json.loads(Path("star-input.json").read_text())
target = json.loads(Path("star-observation.json").read_text())
m, r, c = s["mass_solar"], s["radius_solar"], s["c_km_s"]
unit = s["solar_GM_km3_s2"] * m / (c*c*s["solar_R_km"]*r)
out = []
for name, k, gr in (("GR", kfit(), True), ("linear_shared", kfit(), False),
                    ("linear_refitted", k_linear, False)):
    compactness = k * unit
    pred = c*math.expm1(-.5*math.log1p(-2*compactness)) if gr else c*compactness
    derivative = c*compactness / (1-2*compactness)**1.5 if gr else c*compactness
    sigma_m = derivative*s["mass_error"]/m
    sigma_r = derivative*s["radius_error"]/r
    sigma = math.hypot(sigma_m, sigma_r)
    combined = math.hypot(sigma, target["reported_error_km_s"])
    residual = pred - target["gravitational_cz_km_s"]
    out.append(dict(model=name, k=k, predicted=pred, mr_sigma=sigma,
                    mr_sigma_min=abs(sigma_m-sigma_r), mr_sigma_max=sigma_m+sigma_r,
                    combined=combined, sigma_residual=residual/combined))
write("star-sensitivity.csv", out)
