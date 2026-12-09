"""Descriptive inversion of the observed decay fraction after primary scoring."""
import csv
import json
import math
from pathlib import Path
here=Path(__file__).parent
obs=json.loads((here/"observations.json").read_text())
pred=json.loads((here/"forecasts.json").read_text())["nominal"]
c=json.loads((here/"calibration.json").read_text())
with (here/"clock-reconstruction.csv").open("w") as fh:
    rows=csv.writer(fh); rows.writerow(["case","phase_inventory_interval","independent_decay_interval","decay_SE_counting_at_fixed_calibration"])
    for label,e in obs.items():
        n=e["N_per_terminal_reader"];s=e["decay_alive_dead_missing"][0]/n
        tau=-math.log(s/c["decay_efficiency"])/c["survival_hazard_per_tick"]
        se=math.sqrt((1-s)/(n*s))/c["survival_hazard_per_tick"]
        rows.writerow([label,pred[label]["tau"],tau,se])
