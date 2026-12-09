"""Independent signed field spectroscopy, two probes on a separate uniform field, and reader pilots."""
from pathlib import Path
import argparse,json
import numpy as np
BASE=Path(__file__).resolve().parent
d=json.loads((BASE/"design.json").read_text())
probs={"field_plus":d["source_plus_probability"],"probe_down":np.sin(d["nominal_probe_angle"]/2)**2}
def quadratures(key,angle):
    probs[key+"_x"]=(1+np.cos(angle))/2
    probs[key+"_y"]=(1+np.sin(angle))/2
for state in ["plus","minus"]:
    phase=d["source_phase_if_"+state+"_rad"]
    for sign,sgn in [("positive",1),("negative",-1)]:
        quadratures(state+"_"+sign,sgn*phase)
uniform=d["uniform_calibration_phase_rad"]
quadratures("uniform_label",uniform)
quadratures("uniform_ramsey",uniform*d["ramsey_susceptibility_ratio"])
for i,reader in enumerate(["port","recoil","ramsey"]):
    probs["missing_"+reader]=d["miss_probabilities"][i]
    probs["flip_"+reader]=d["symmetric_flip_given_return"][i]
n=d["calibration_cohort_n"]
rng=np.random.Generator(np.random.PCG64(d["calibration_seed"]))
out={"cohort_n":n,"counts":{k:int(rng.binomial(n,v)) for k,v in probs.items()}}
p=argparse.ArgumentParser()
p.add_argument("--out",type=Path,required=True)
p.parse_args().out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
