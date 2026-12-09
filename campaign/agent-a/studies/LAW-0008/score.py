"""Score the published summaries. Never fit parameters to the endpoints."""
from pathlib import Path
import json

here = Path(__file__).resolve().parent
d = json.loads((here/"design.json").read_text())
x = json.loads((here/"extraction.json").read_text())
f = json.loads((here/"forecasts.json").read_text())
shape = {}
for label, exponents in f["two_ring_exponents"].items():
    flags = []
    for alpha, measured in zip(exponents,x["slope_fits"]):
        flags.append(abs(alpha-measured["exponent"]) <= measured["half_width"])
    shape[label] = {"in_published_interval": flags,
                    "joint": "retained" if all(flags) else "mixed" if any(flags) else "incompatible"}
observed = x["outer_approx_arcsec"]
guard = d["approx_endpoint_guard_arcsec"]
pred = [item["thin_screen_center_arcsec"] for item in f["outer_predictions"]]
differences = [a-b for a,b in zip(observed,pred)]
minimum = observed[1]-observed[0]-2*guard
limit = f["outer_fixed_material_max_one_day_arcsec_at_100pc"]
result = {"shape":shape,"measured_outer_approx_arcsec":observed,
          "outer_approx_minus_nominal_arcsec":differences,
          "one_shared_nominal_calibration_pass":all(abs(t)<=guard for t in differences),
          "minimum_guarded_outer_advance_arcsec":minimum,
          "max_material_distance_from_guarded_motion_pc":limit*d["fixed_plane_min_pc"]/minimum,
          "min_material_speed_in_c_at_100pc":minimum/limit,
          "fixed_material_plane_pass":minimum<=limit}
(here/"results.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
