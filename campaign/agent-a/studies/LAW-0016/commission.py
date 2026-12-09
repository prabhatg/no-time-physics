"""Independent finite source, detector and oscillation calibrations performed before scoring."""
import argparse,json,math
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
d=json.loads((here/"design.json").read_text())
s=d["nominal"]
p={"A_survival_t1":math.exp(-s['ka']),"B_survival_t1":math.exp(-s['kb']),
   "gate_survival_t1":math.exp(-s['stop']),"closed_swap_t04":math.sin(.4*s['g'])**2,
   "detuning_quadrature_t02":(1+math.sin(.2*s['delta']))/2,
   "mid_ramsey_t025":(1+math.exp(-(.5*s['ka']+s['mid'])*.25))/2,
   "strong_ramsey_t0025":(1+math.exp(-(.5*s['ka']+s['strong'])*.025))/2}
rng=np.random.Generator(np.random.PCG64(d["pilot_seed"]))
a=argparse.ArgumentParser()
a.add_argument("--out",type=Path,required=True)
a.parse_args().out.write_text(json.dumps({"n_each":d["pilot_n"],"counts":{k:int(rng.binomial(d["pilot_n"],v)) for k,v in p.items()}},indent=2)+"\n")
