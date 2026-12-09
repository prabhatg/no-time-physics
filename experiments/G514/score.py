"""Evaluate frozen forecasts and account for every simulated readout."""
import csv
import json
import math
from pathlib import Path
import model
root=Path(__file__).resolve().parent
inputs=json.loads((root/"inputs.json").read_text())
forecasts=json.loads((root/"forecasts.json").read_text())
eid=inputs["id"]
tol=inputs["tolerance"]
scores=[]
ledger=[]
absorber=[]
shots=inputs["issued_per_profile"]
miss=sum(i%37==0 for i in range(1,shots+1))
empty=sum(i%37!=0 and i%53==0 for i in range(1,shots+1))
n=shots-miss-empty
def read_pair_components(pairs):
    arr=[a/b for a,b in pairs]
    return arr[0] if len(arr)==1 else arr[0]-arr[1]
for r,f in zip(inputs["cases"],forecasts,strict=True):
    fine=model.records(eid,r,4096)
    coarse=model.records(eid,r,1024)
    exact=read_pair_components(fine)
    counts=[]
    for j,(joint,accepted) in enumerate(fine):
        assert -1e-12<=joint<=accepted+1e-12 and accepted<=1+1e-12
        # Equal-weight stratified Born records for the return cohort. This is a deterministic
        # fixture, so a binomial confidence interval would be inappropriate.
        yes=math.floor(min(1,max(0,joint))*n+.5)
        valid=math.floor(min(1,max(0,accepted))*n+.5)
        ledger.append(dict(case=f["case"],profile=j,issued=shots,missed_return=miss,exhausted=empty,
                           positive= yes,negative_accepted=valid-yes,vetoed=n-valid,returned=n))
        if eid=="G511":
            lost=math.floor(model.absorption(r)*n+.5)
            assert yes+lost<=n
            absorber.append(dict(case=f["case"],returned=n,electron_positive=yes,absorbed_in_sheet=lost,
                                 returned_other_flavor=n-lost-yes))
        counts.append((yes,valid))
        assert yes+(valid-yes)+(n-valid)+miss+empty==shots and valid>0
    obs=read_pair_components(counts)
    scores.append({**f,"observed":obs,"independent":exact,"candidate_minus_observed":f["candidate"]-obs,
                   "rival_minus_observed":f["rival"]-obs,"candidate_minus_independent":f["candidate"]-exact,
                   "coarse_minus_fine":read_pair_components(coarse)-exact})
def write_csv(name, rows):
    with (root/name).open("w",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows([{k:(format(v,".12g") if isinstance(v,float) else v) for k,v in row.items()} for row in rows])
if eid=="G511":
    write_csv("absorber-ledger.csv",absorber)
write_csv("scores.csv",scores)
write_csv("trial-ledger.csv",ledger)
def peak(key):
    return max(scores,key=lambda r:abs(r[key]))
w=peak("rival_minus_observed")
summary={"id":eid,"settings":len(scores),"candidate_outside":sum(abs(s["candidate_minus_observed"])>tol for s in scores),
         "rival_outside":sum(abs(s["rival_minus_observed"])>tol for s in scores),
         "max_candidate_error":abs(peak("candidate_minus_observed")["candidate_minus_observed"]),
         "max_rival_error":abs(w["rival_minus_observed"]),"worst_rival_case":w["case"],"worst_rival_signed":w["rival_minus_observed"],
         "worst_rival_observed":w["observed"],"worst_rival_forecast":w["rival"],"max_independent_error":abs(peak("candidate_minus_independent")["candidate_minus_independent"]),
         "max_grid_change":abs(peak("coarse_minus_fine")["coarse_minus_fine"]),"totals":{k:sum(row[k] for row in ledger) for k in ["issued","missed_return","exhausted","returned","vetoed","positive","negative_accepted"]}}
(root/"summary.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
# Plot absolute prediction and readout. SVG coordinates and labels are independent of platform fonts.
lo=-1.0 if eid in ('T448','G510','T449','G512') else 0.
def y(v): return 212-170*(v-lo)/(1-lo)
elems=['<svg xmlns="http://www.w3.org/2000/svg" width="590" height="270" viewBox="0 0 590 270" role="img"><title>'+eid+' held-out detector readings</title><rect width="590" height="270" fill="white"/>',
       '<g font-family="sans-serif" font-size="12" fill="#222">',
       '<text x="42" y="18">'+eid+'  '+('Difference of probabilities' if lo<0 else 'Probability')+'</text>']
for tick in ([0,.25,.5,.75,1] if lo==0 else [-1,-.5,0,.5,1]):
    yy=y(tick)
    elems.append(f'<path d="M44 {yy:.2f} H535" stroke="#ddd"/><text x="9" y="{yy+4:.2f}">{tick:g}</text>')
for j,s in enumerate(scores):
    x=57+65*j
    elems.extend([f'<text x="{x-3}" y="235">{j}</text>',
                  f'<circle cx="{x}" cy="{y(s["observed"]):.2f}" r="5" fill="white" stroke="#222"/>',
                  f'<circle cx="{x}" cy="{y(s["candidate"]):.2f}" r="2.5" fill="#006994"/>',
                  f'<path d="M{x-4} {y(s["rival"]):.2f} h8" stroke="#cf541a" stroke-width="3"/>'])
elems.append('<text x="44" y="258">Case ID</text><text x="150" y="258">○ readout</text><text x="270" y="258" fill="#006994">● candidate</text><text x="411" y="258" fill="#af4114">— rival</text></g></svg>')
(root/"figure.svg").write_text("\n".join(elems)+"\n")
