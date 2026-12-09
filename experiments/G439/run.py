import csv
import json
import math
import os
import sys
from pathlib import Path

import bench
from bench import ID, body

def write_csv(name,rows):
    with open(name,"w",newline="") as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

cases=json.loads(Path("cases.json").read_text())
policy=json.loads(Path("registration.json").read_text())
tol=policy["absolute_tolerance"]
if sys.argv[1]=="freeze":
    out=[]
    for c in cases:
        A=body(None,c,"candidate")
        B=body(None,c,"rival")
        for key in A:
            out.append(dict(trial=c["trial"],channel=key,candidate=format(A[key],".16g"),rival=format(B[key],".16g")))
    write_csv("forecast.csv",out)
    sys.exit()
with open("forecast.csv") as f:
    forecasts={(r["trial"],r["channel"]):r for r in csv.DictReader(f)}
rows=[]
records=[]
refinement=[]
for c in cases:
    # Telemetry path is a separate flat laboratory link in the synthetic apparatus.
    flight=2*c["link"]
    status=("missed_return" if flight>c["deadline"] else
            "exhausted_record" if c["capacity"]<2 else "observed")
    records.append(dict(trial=c["trial"],status=status,roundtrip=flight,deadline=c["deadline"],capacity=c["capacity"]))
    if status!="observed": continue
    result=body(None,c,"bench")
    bench.REFINE=2
    fine=body(None,c,"bench")
    bench.REFINE=1
    for key,obs in result.items():
        refinement.append(dict(trial=c["trial"],channel=key,registered_grid=obs,doubled_grid=fine[key],fine_minus_registered=fine[key]-obs))
        fr=forecasts[c["trial"],key]
        pred,other=float(fr["candidate"]),float(fr["rival"])
        rows.append(dict(trial=c["trial"],channel=key,observed=obs,candidate=pred,rival=other,candidate_minus_observed=pred-obs,rival_minus_observed=other-obs))
write_csv("records.csv",records)
write_csv("scores.csv",rows)
write_csv("refinement.csv",refinement)
counts={s:sum(r["status"]==s for r in records) for s in ("observed","exhausted_record","missed_return")}
channels={}
for name in sorted({r["channel"] for r in rows}):
    rs=[r for r in rows if r["channel"]==name]
    ca=max(rs,key=lambda r:abs(r["candidate_minus_observed"]))
    ri=max(rs,key=lambda r:abs(r["rival_minus_observed"]))
    channels[name]=dict(min_observed=min(r["observed"] for r in rs),max_observed=max(r["observed"] for r in rs),worst_candidate_signed=ca["candidate_minus_observed"],candidate_trial=ca["trial"],worst_rival_signed=ri["rival_minus_observed"],rival_trial=ri["trial"])
passed=lambda label:sum(all(abs(r[label+"_minus_observed"])<=tol for r in rows if r["trial"]==c["trial"]) for c in records if c["status"]=="observed")
summary=dict(issued=len(records),**counts,all_channel_candidate_pass=passed("candidate"),all_channel_rival_pass=passed("rival"),tolerance=tol,channels=channels)
Path("metrics.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
channel=policy["plot"]
rs=[r for r in rows if r["channel"]==channel]
series=["observed","candidate","rival"]
vals=[r[k] for k in series for r in rs]; lo,hi=min(vals),max(vals)
amp=hi-lo or 1.; lo-=amp*.07; hi+=amp*.07
X=lambda i: 76+i*568/max(1,len(rs)-1)
Y=lambda v: 205-139*(v-lo)/(hi-lo)
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 690 270"><rect width="690" height="270" fill="white"/><g font-family="sans-serif" fill="#101a20" font-size="13">',f'<text x="18" y="23">{ID} — {channel.replace("_"," ")}</text>',f'<text x="3" y="75">{hi:.3g}</text><text x="3" y="207">{lo:.3g}</text>','<path d="M73 61 V207 H650" stroke="#657581" fill="none"/><text x="238" y="252">Returned trial in registered order</text>']
for i,(k,col) in enumerate(zip(series,["#18262f","#0087a0","#ae5125"])):
    svg.append(f'<text x="{100+140*i}" y="49" fill="{col}">{k}</text>')
    for j,r in enumerate(rs):
        x,y=X(j),Y(r[k])
        if k=="observed": svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" stroke="{col}" fill="none"/>')
        elif k=="candidate": svg.append(f'<path d="M{x-3:.1f} {y:.1f}h6" stroke="{col}" stroke-width="2"/>')
        else: svg.append(f'<path d="M{x:.1f} {y-3:.1f}v6" stroke="{col}" stroke-width="2"/>')
svg.append("</g></svg>");Path("figure.svg").write_text("\n".join(svg)+"\n")
