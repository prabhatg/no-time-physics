"""Geometry-only forecast. Imports no fitted X-ray growth measurements."""
import json
from datetime import datetime
from math import sqrt
from pathlib import Path

here = Path(__file__).resolve().parent
d = json.loads((here/"design.json").read_text())
elapsed = (datetime.fromisoformat(d["xmm_start_utc"])-datetime.fromisoformat(d["trigger_utc"])).total_seconds()
width, n = d["slice_width_s"],d["exposure_slices"]
R, c, pc = d["arcsec_per_radian"],d["c_m_s"],d["pc_m"]
def angle(delay, dist):
    return R * sqrt(2*c*delay/(dist*pc))
def material_max(duration, dist):
    return R*c*duration/(dist*pc)
dist0,dist1 = d["illustrative_near_sheet_range_pc"]
epoch0, epoch1 = d["illustrative_soft_epoch_offset_s"]
rows = []
for index in (0,n-1):
    a = elapsed + width*index
    rows.append({
        "bin":index+1,"start_s_from_trigger":a,"end_s_from_trigger":a+width,
        "thin_screen_center_arcsec":angle(a+width/2,d["outer_map_peak_pc"]),
        "corner_envelope_arcsec":[angle(a-epoch1,dist1),angle(a+width-epoch0,dist0)]})
result = {
    "two_ring_exponents":{name:[x,x] for name,x in d["slope_predictions"].items()},
    "outer_predictions":rows,
    "outer_fixed_material_max_one_day_arcsec_at_100pc":material_max(d["conservative_elapsed_s"],d["fixed_plane_min_pc"]),
    "outer_fixed_material_max_one_day_arcsec_at_map_peak":material_max(d["conservative_elapsed_s"],d["outer_map_peak_pc"])
}
(here/"forecasts.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
