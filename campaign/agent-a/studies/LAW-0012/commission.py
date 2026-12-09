"""Separate finite calibration cohorts. No held apparatus inputs or scored cases."""
from pathlib import Path
import json
import argparse
import numpy as np
here=Path(__file__).resolve().parent
d=json.loads((here/"design.json").read_text())
n=d["calibration_trials_per_reader"]
rng=np.random.Generator(np.random.PCG64(d["calibration_seed"]))
# Alternative gates expose only clockwise/counterclockwise, first passage parity or
# decay/clockwise. Their proportions are consequences of the nominal local race.
registers={
    "forward_in_rotor_marks":int(rng.binomial(n,4/5)),
    "even_phase_after_one_gate":int(rng.binomial(n,9/14)),
    "decay_before_cw_reference":int(rng.binomial(n,1/10))}
p=argparse.ArgumentParser()
p.add_argument("--out",type=Path,required=True)
p.parse_args().out.write_text(json.dumps({"cohort_n":n,"count":registers},indent=2)+"\n")
