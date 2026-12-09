"""Identify whether bootstrap replay differences arise before response unfolding."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np

p=argparse.ArgumentParser()
p.add_argument("--outcomes",type=Path,required=True)
p.add_argument("--design",type=Path,required=True)
p.add_argument("--out",type=Path,required=True)
a=p.parse_args()
d=json.loads(a.design.read_text())
out=json.loads(a.outcomes.read_text())["settings"]
keys=sorted(out)
pairs=np.array([[out[k][field] for field in ("holdout_counts_by_switch","quadrature_counts_by_switch")] for k in keys]).sum(axis=2)
seed=d['bootstrap']['score_seed']
g=np.random.Generator(np.random.PCG64(seed))
rawbit=np.random.PCG64(seed).random_raw(1000).astype('<u8')
H=hashlib.sha256()
per_draw=[]
for draw in range(1000):
    h=hashlib.sha256()
    for cases in pairs:
        for cells in cases:
            n=int(cells.sum())
            data=g.multinomial(n,cells/n).astype('<i8').tobytes()
            H.update(data)
            h.update(data)
    per_draw.append(h.hexdigest())
r={"numpy":np.__version__,"seed":seed,"first_1000_raw_PCG64_words_sha256":hashlib.sha256(rawbit.tobytes()).hexdigest(),
   "bootstrap_count_array_sha256":H.hexdigest(),"first_draw_sha256":per_draw[0],
   "all_draw_digests":per_draw}
a.out.write_text(json.dumps(r,indent=2)+"\n")
