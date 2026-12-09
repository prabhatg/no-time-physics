"""Generate only registered physical forecasts. Never calls the reference integrator."""
import csv,json
from pathlib import Path
import model
cfg=json.loads(Path("study.json").read_text());i=cfg["axis"];out=[]
if hasattr(model,"physical"):
    # Original measurements have already been published. Freeze physical
    # predictions without calculating or recording their residuals.
    label,p,a,y,sp,sa=model.physical(i,1024)
    out.append(dict(case=label,physical_prediction=p,physical_alternative=a))
else:
    for c in model.CASES:
        if hasattr(model,"ledger"):
            d,k=model.ledger(c),model.ledger(c,False)
            rival=("pressureless","pressureless","unconfined","shell_only","pressureless")[i]
            p=model.predicted(d,"complete")[i]-model.predicted(k,"complete")[i]
            a=0 if rival=="shell_only" else model.predicted(d,rival)[i]-model.predicted(k,rival)[i]
        elif hasattr(model,"body"):
            p=model.body(c,True,"exact")[0][i]-model.body(c,False,"exact")[0][i]
            a=model.weak(c,True)[i]-model.weak(c,False)[i]
        else:
            p=model.analytic(c,True)[i]-model.analytic(c,False)[i]
            a=model.analytic(c,True,dust=i!=4,clear=i==4)[i]-model.analytic(c,False)[i]
        out.append(dict(case=c[0],physical_prediction=p,physical_alternative=a))
with open("forecast.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
