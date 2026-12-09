import csv
import json
import sys
from pathlib import Path
from rules import readings

def csvout(n,rows):
    with open(n,'w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
def store(n,a):Path(n).write_text(json.dumps(a,indent=2,sort_keys=True,allow_nan=False)+'\n')
reg=json.loads(Path('registration.json').read_text());cases=json.loads(Path('cases.json').read_text())
k=reg['id'];tol=reg['tolerance']
if sys.argv[1]=='freeze':
    csvout('forecast.csv',[dict(case=c['label'],candidate=readings(k,c)[0],rival=readings(k,c,rival=True)[0]) for c in cases]);sys.exit()
with open('forecast.csv') as f:fc=list(csv.DictReader(f))
rows=[];raw=[]
for c,r in zip(cases,fc,strict=True):
    assert c['label']==r['case']
    pred=float(r['candidate']);alt=float(r['rival'])
    obs,details=readings(k,c,numeric=True)
    # A different serialization and fresh opaque labels must preserve the same
    # physical contacts. This check is a repeatability test within the model.
    check,_=readings(k,{**c,'label_seed':c['label_seed']+991},numeric=True)
    status=('missed_return' if c['route_hops']>c['route_credit'] else 'exhausted_record' if c['slots']<1 else 'returned')
    if 'returned_mass' in details:assert abs(details['returned_mass']+details['reserve_exhausted_mass']-1)<1e-12
    rows.append(dict(case=c['label'],role=c['role'],status=status,candidate=pred,rival=alt,observed=obs if status=='returned' else '',candidate_minus_observed=pred-obs if status=='returned' else '',rival_minus_observed=alt-obs if status=='returned' else '',relabel_change=check-obs if status=='returned' else ''))
    raw.append(dict(case=c['label'],status=status,physical_trace=details))
csvout('scores.csv',rows);store('local-records.json',raw)
rr=[r for r in rows if r['status']=='returned'];held=[r for r in rr if r['role']=='held-out']
by={k:sum(r['status']==k for r in rows) for k in ['returned','missed_return','exhausted_record']}
m=dict(issued=len(rows),status_counts=by,returned_heldout=len(held),candidate_pass=sum(abs(r['candidate_minus_observed'])<=tol for r in held),rival_pass=sum(abs(r['rival_minus_observed'])<=tol for r in held),candidate_worst=max(held,key=lambda r:abs(r['candidate_minus_observed'])),rival_worst=max(held,key=lambda r:abs(r['rival_minus_observed'])),relabel_change=max(abs(r['relabel_change']) for r in rr))
store('metrics.json',m)
series=['observed','candidate','rival'];lo=min(r[k] for k in series for r in rr);hi=max(r[k] for k in series for r in rr);dx=(hi-lo or 1)*.1;lo-=dx;hi+=dx
X=lambda i:100+65*i;Y=lambda v:191-125*(v-lo)/(hi-lo)
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 245"><rect width="660" height="245" fill="white"/><g font-size="12" font-family="sans-serif" fill="#182c37">',f'<text x="10" y="23">{k} · {reg["units"]}</text>',f'<text x="10" y="74">{hi:.3g}</text><text x="10" y="193">{lo:.3g}</text>','<path d="M80 63V195H600" stroke="#758892" fill="none"/><text x="194" y="229">Returned preparations in registered order</text>']
for j,(n,color) in enumerate(zip(series,['#162d3d','#007486','#a65324'])):
    svg.append(f'<text x="{96+140*j}" y="46" fill="{color}">{n}</text>')
    for i,r in enumerate(rr):
        x,y=X(i),Y(r[n])
        if j==0:svg.append(f'<circle cx="{x}" cy="{y:.1f}" r="5" stroke="{color}" fill="none"/>')
        elif j==1:svg.append(f'<path d="M{x-3} {y:.1f}h6" stroke-width="2" stroke="{color}"/>')
        else:svg.append(f'<path d="M{x} {y-3:.1f}v6" stroke-width="2" stroke="{color}"/>')
Path('figure.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
