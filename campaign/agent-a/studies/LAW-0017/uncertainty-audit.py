"""Post-score uncertainty and stage audit. Uses only the published counts and covariance."""
import json
from pathlib import Path
import numpy as np
from predict import FEATURE

p=Path(__file__).resolve().parent
read=lambda name:json.loads((p/name).read_text())
r,raw,f=read("results.json"),read("raw.json"),read("forecasts.json")
C=np.array(f["calibration_covariance"])
rows={}
for j,group in enumerate(r["groups"]):
    y=np.array(r["measured"][j])
    coef=np.array(f["models"]["routed"]["calibration_jacobian"][j][-3])
    n=r["issued_pairs"][j]
    stat=np.sqrt(max(0,(y[:36]@(FEATURE[-3]**2)-y[-3]**2)/(n-1)))
    cal=np.sqrt(coef@C@coef)
    rows[group]={"D_count_se":float(stat),"D_cal_se":float(cal),"D_combined_se":float(np.hypot(cal,stat))}
ledger=raw["ledger"]["by_arm"]
counts=sum(np.array(z["terminal_by_command_death_gate_loss"]) for z in ledger.values()).sum(axis=2)
stages={}
for command,data in enumerate(counts):
    at_risk=int(sum(data))
    results=[]
    for gate in range(1,4):
        deaths=int(data[gate])
        fraction=deaths/at_risk
        results.append({"at_risk":at_risk,"deaths":deaths,"death_fraction":fraction,
                        "conditional_SE":float(np.sqrt(fraction*(1-fraction)/at_risk))})
        at_risk-=deaths
    stages[str(command)]=results
out={"note":"Descriptive uncertainty computed after scoring; finite calibration and held event samples separately reported. Stage hazards pool the truthful simulator ledger by received command.",
     "signed_contrast_uncertainty":rows,"stage_hazard":stages,
     "missing_totals":{"exactly_one":sum(v["missing_one_endpoint_pairs"] for v in ledger.values()),
                       "both":sum(v["missing_both_endpoints_pairs"] for v in ledger.values()),
                       "endpoint_records":sum(v["missed_live"]+v["missed_dead"] for v in ledger.values())}}
(p/"uncertainty-audit.json").write_text(json.dumps(out,indent=2)+"\n")
