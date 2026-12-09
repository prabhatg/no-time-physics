import json
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent
load=lambda name:json.loads((p/name).read_text())
r,f,d=load("readings.json"),load("forecasts.json"),load("design.json")
readings=[]
ids=[c[0] for c in d["cases"]]
for c in ids:
    row=r[c]; n=row["issued_per_reader"]
    k=np.array(row["clicks_by_lap_and_uncaught"],dtype=float)
    assert k.sum()==n==row["port_plus"]+row["port_minus"]
    assert row["initial_latch_device_quanta"]==row["terminal_other_quanta"]+row["irreversible_catch_quanta"]
    assert (row["missing_ports"],row["missing_latches"])==(0,0)
    readings.append(np.array([row["port_minus"]/n,1-k[-1]/n,*list(k/n)]))
scores={}
for model,t in f["models"].items():
    j=0
    scores[model]={}
    for c,v in zip(ids,readings):
        sub=slice(j,j+len(v)); mu=np.asarray(t["forecast"])[sub];half=np.asarray(t["halfwidth"])[sub]
        ok=np.abs(mu-v)<=half
        scores[model][c]={"all_columns":bool(all(ok)),"passed":ok.tolist(),"max_bound_fraction":float(max(abs(mu-v)/half))}
        j+=len(v)
(p/"results.json").write_text(json.dumps({"readings":dict(zip(ids,[a.tolist() for a in readings])),
                                          "scores":scores},indent=2)+"\n")
