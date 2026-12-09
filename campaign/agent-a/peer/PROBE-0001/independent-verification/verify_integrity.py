"""Verify both sets of hash commitments and reconstruct each issued-count table."""
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

data=Path(sys.argv[1])
def load(path): return json.loads(path.read_text())

def check(path,entry):
    content=path.read_bytes()
    digest=hashlib.sha256(content).hexdigest()
    if digest!=entry["sha256"] or len(content)!=entry["bytes"]:
        raise ValueError(f"Committed bytes disagree: {path}")
    return digest

def main():
    c=load(data/"inputs/commitments.json")
    s1=c["stage_1_design_freeze"]
    s2=c["stage_2_after_acquisition"]
    result={"B_reveal":{},"A_forecasts":{},"B_prediction_inputs":{}}
    pairs=(("sealed-source.tar.gz",s1["sealed_source_tar_gz"]),
           ("hidden-settings.json",s2["hidden_settings_json"]),
           ("forecast.json",s2["forecast_json"]),("outcomes.json",s2["outcomes_json"]),
           ("ledger.npz",s2["ledger_npz"]))
    for name,record in pairs:
        result["B_reveal"][name]=check(data/"reveal"/name,record)
    for name,record in s2["public_inputs"].items():
        result["B_prediction_inputs"][name]=check(data/"inputs"/name,record)
    domain=b"no-time-physics/PROBE-0001/Agent-A/case-forecast/v1\0"
    for prefix,file in (("primary","commitment.public.json"),("sublevel","sublevel-clarified-commitment.json")):
        d=data/"a"
        salt=bytes.fromhex((d/(prefix+"-salt.hex")).read_text().strip())
        forecast=(d/(prefix+"-forecast.json")).read_bytes()
        digest=hashlib.sha256(domain+salt+forecast).hexdigest()
        if len(salt)!=32 or digest!=load(d/file)["commitment"]:
            raise ValueError("A commitment mismatch: "+prefix)
        result["A_forecasts"][prefix]=digest
    z=np.load(data/"reveal/ledger.npz",allow_pickle=False)
    out=load(data/"reveal/outcomes.json")["settings"]
    recorded=load(data/"inputs/raw-counts.json")["settings"]
    confirmed=0;missing={}
    for setting,row in out.items():
        positions=[]
        for wave in ("holdout","quadrature"):
            keys=[f"{setting}_{wave}_{k}" for k in ("position","switch","recorded")]
            pos,sw,cells=[z[key] for key in keys]
            if len(pos)!=100000 or len(np.unique(pos))!=100000 or (pos<0).any():
                raise ValueError("Bad issue positions")
            positions.append(pos)
            if not np.all((0<=cells)&(cells<9)) or not np.all((0<=sw)&(sw<2)):
                raise ValueError("Bad ledger index")
            table=np.bincount(sw.astype(int)*9+cells,minlength=18).reshape(2,9)
            np.testing.assert_array_equal(table,row[wave+"_counts_by_switch"])
            np.testing.assert_array_equal(table.sum(axis=1),recorded[setting][wave+"_switch_counts"])
            confirmed+=int(table.sum())
            missing[wave]=missing.get(wave,0)+int(table[:,[2,5,6,7,8]].sum())
        if len(np.intersect1d(*positions))!=0:
            raise ValueError("Registered and quadrature issue positions overlap")
    result["ledger"]={"issues_rebuilt":confirmed,"distinct_switch_resolved_tables":len(out)*4,
                      "incomplete_issues":missing}
    print(json.dumps(result,indent=2))

if __name__=="__main__":
    main()
