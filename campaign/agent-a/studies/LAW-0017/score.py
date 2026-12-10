"""Score held-out, per-issued pair records only against the prerecorded forecast file."""
import json
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent
read=lambda name:json.loads((p/name).read_text())
f,d,r=read("forecasts.json"),read("design.json"),read("raw.json")
idx={tuple(k):j for j,k in enumerate(f["cell_order"])}
counts=np.zeros((5,36),dtype=int)
for arm,c,z1,z2,y1,y2,n in r["cells"]:
    j=idx[(z1,z2,y1,y2)]
    counts[["straight","cross","random"].index(arm),j]+=n
    if arm=="random":
        counts[3+c,j]+=n
ns=counts.sum(axis=1)
if sum(ns[:3])!=d["issued_pairs"] or ns[2]!=ns[3]+ns[4]:
    raise ValueError("Issued denominators disagree")
if np.any(ns<np.array(d["min_issues_per_group"])):
    raise ValueError("Inconclusive: too few random assignments for the frozen bounds")
def features(row):
    z1,z2,y1,y2=row
    both=int(2 not in (y1,y2))
    return [(z1-z2)*(int(y1==1)-int(y2==1))*both,(int(y1==1)+int(y2==1))/2,both]
fractions=counts/ns[:,None]
obs=np.hstack([fractions, fractions@np.array([features(k) for k in f["cell_order"]])])
out={"groups":f["groups"],"issued_pairs":ns.tolist(),"measured":obs.tolist(),"scores":{}}
for model,t in f["models"].items():
    if "same_as" in t:
        t=f["models"][t["same_as"]]
    frac=(obs-np.asarray(t["mean"]))/np.array(t["halfwidth"])
    out["scores"][model]={"passed":(abs(frac)<=1).tolist(),
                         "all_channels_by_group":(abs(frac)<=1).all(axis=1).tolist(),
                         "max_bound_fraction":abs(frac).max(axis=1).tolist()}
(p/"results.json").write_text(json.dumps(out,indent=2)+"\n")
