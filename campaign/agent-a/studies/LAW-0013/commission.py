"""Independent, simulated pre-acquisition control runs for the reference interferometers."""
import json
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent
d=json.loads((p/"design.json").read_text())
n=d["pilot_count"]
r=np.random.Generator(np.random.PCG64(d["pilot_seed"]))
# One-particle amplitude reference fixes the angle magnitude and exchange-phase branch.
# The two occupied-pair controls prepare |11> in both coherent path arms.
expectations={"A_return_X":2**-0.5,"hop_minus_Y":2**-0.5,
              "zero_X":1., "zero_Y":0., "active_X":0.,"active_Y":1.}
out={k:{"issued":n,"plus":int(r.binomial(n,(1+v)/2))}
     for k,v in expectations.items()}
(p/"calibration.json").write_text(json.dumps(out,indent=2)+"\n")
