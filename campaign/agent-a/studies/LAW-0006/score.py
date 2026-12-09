import json
from pathlib import Path
import numpy as np

p = Path(__file__).resolve().parent
load = lambda name: json.loads((p/name).read_text())
d,f,r = load("design.json"),load("forecasts.json"),load("readings.json")
c = d["c"]
unit = np.array([c**4,c**2])/f["G_from_fixture"] # a=1, kBT=1 in the frozen unit system
values=np.concatenate([np.asarray(r[k]["frequency_and_acceleration"])*unit for k in f["order"]])
out={"order":f["order"],"normalized":values.tolist(),"survives":{},
     "max_normalized_refinement":np.max([np.abs(r[k]["refinement_delta"]*unit) for k in r],axis=0).tolist()}
for model,table in f["models"].items():
    difference=np.abs(np.array(table["mean"])-values)
    admitted=difference <= np.array(table["half"])
    out["survives"][model]={k:bool(all(admitted[j*2:j*2+2])) for j,k in enumerate(f["order"])}
(p/"results.json").write_text(json.dumps(out,indent=2)+"\n")
