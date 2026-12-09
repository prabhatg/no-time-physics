"""Score independent terminal decay and encoder records against prescore forecasts."""
import json
from pathlib import Path
here=Path(__file__).resolve().parent
obs=json.loads((here/"observations.json").read_text())
pred=json.loads((here/"forecasts.json").read_text())["nominal"]
c=json.loads((here/"calibration.json").read_text())
out={}
for name,d in obs.items():
    n=d["N_per_terminal_reader"]
    assert sum(d["decay_alive_dead_missing"])==n==d["position_seen"]+d["position_missed"]
    s=d["decay_alive_dead_missing"][0]/n
    x=d["position_seen"]/n*d["endpoint_mark"]*c["stage_pitch"]
    row={"issued_survival_reading":s,"issued_position_reading":x}
    for key in ("issued_survival","phase_only_survival","all_lab_energy_as_heat_survival"):
        row[key+"_pass"]=abs(s-pred[name][key])<=c["terminal_probability_bound"]
    for key in ("issued_position","terminal_equal_spacing_position"):
        row[key+"_pass"]=abs(x-pred[name][key])<=c["issued_spatial_mean_bound"]
    traj=d["audit_trajectory"]
    for t in traj:
        # Initial and final energy of source plus shuttle; all values c=1.
        assert abs((t['p']**2+t['mass']**2)**.5+t['E_bank']-(c['rest_energy_M0_c2']+c['bank_initial']))<1e-10
    out[name]=row
(here/"scores.json").write_text(json.dumps(out,indent=2)+"\n")
