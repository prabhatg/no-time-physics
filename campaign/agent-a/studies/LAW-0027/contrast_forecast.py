"""Calculate predictions and calibration envelopes without reading ordinates."""
import csv
import json
from pathlib import Path
from statistics import NormalDist

rows = list(csv.DictReader((Path(__file__).parent / "velocities.csv").open()))
c = 299792458.
z = NormalDist().inv_cdf(.9975)
f = 59.
fc, sigma_fc = 617., 42.
beta = (f / fc)**2
beta_lo = (f / (fc + z * sigma_fc))**2
beta_hi = (f / (fc - z * sigma_fc))**2

def kinetic(hi, lo):
    return -(hi**2 - lo**2) / (2 * c**2)

def velocity(index, key):
    return float(rows[index][key])

k = kinetic(velocity(-1, "speed_m_s"), velocity(0, "speed_m_s"))
k_lo = kinetic(velocity(-1, "spread_envelope_hi_m_s"), velocity(0, "spread_envelope_lo_m_s"))
k_hi = kinetic(velocity(-1, "spread_envelope_lo_m_s"), velocity(0, "spread_envelope_hi_m_s"))
# If the published points already include an RF-Stark correction, its
# residual is smaller than the raw shift. Also bracket a historical correction
# made with the previously published 400 MHz coefficient.
old = (f / 400.)**2
# Possible residual coefficients for displayed values: raw (beta), correction
# with modern value (zero), or subtraction based on historical value (beta-old).
res_lo, res_hi = min(0., beta_lo-old), max(0., beta_hi)
def span(mult_low, mult_high):
    return [min(a*b for a in (k_lo, k_hi) for b in (mult_low, mult_high)),
            max(a*b for a in (k_lo, k_hi) for b in (mult_low, mult_high))]
print(json.dumps({"baseline_and_test_settings": [1,7], "signed_high_minus_low_v2_over_minus_2c2": k,
                  "shared_stark_beta": beta, "coefficient_99p5_interval": [beta_lo,beta_hi],
                  "raw_conditional_forecasts": {"kinetic_plus_stark": k * (1+beta), "stark_only": k*beta},
                  "raw_conditional_spans": {"kinetic_plus_stark": span(1+beta_lo,1+beta_hi),
                                            "stark_only": span(beta_lo,beta_hi)},
                  "correction_convention_spans": {"kinetic_plus_stark": span(1+res_lo,1+res_hi),
                                                  "stark_only": span(res_lo,res_hi)},
                  "ordinate_critical_z_two_sided_99p5": z},indent=2))
