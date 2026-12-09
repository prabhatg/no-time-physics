"""Freeze registered forecasts or measure a previously frozen fixture."""
import csv
import json
import platform
import sys
from pathlib import Path
from model import forecast,observe

def csvwrite(name,rows):
    with open(name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def js(name,x):Path(name).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
reg=json.loads(Path('registration.json').read_text());k=reg['id'];cases=json.loads(Path('cases.json').read_text())
if sys.argv[1]=='freeze':
    fs=[dict(case=c['label'],port=c['port'],candidate=forecast(k,c,False),rival=forecast(k,c,True)) for c in cases]
    csvwrite('forecast.csv',fs);sys.exit()
with open('forecast.csv') as f:fs=list(csv.DictReader(f))
rows=[];events=[];issues=[]
for c,fr in zip(cases,fs,strict=True):
    # Distinct terminal telemetry budget. Broken return trace and a full
    # memory have no scalar outcome. Their issued event words are retained.
    val,detail=observe(k,c)
    route=3 if c['port']=='missed_return' else 2
    capacity=0 if c['port']=='exhausted_record' else 1
    status='missed_return' if route>2 else ('exhausted_record' if capacity<1 else 'returned')
    for w,*parts in detail:events.append(dict(case=c['label'],port=c['port'],word=w,trace=parts[0] if len(parts)==1 else parts,terminal=status))
    issues.append(dict(case=c['label'],port=c['port'],status=status,issued_histories=len(detail),route_links=route,available_link_packets=2,remaining_slots=capacity))
    if status!='returned': continue
    p,r=float(fr['candidate']),float(fr['rival'])
    rows.append(dict(case=c['label'],histories=len(detail),observed=val,candidate=p,rival=r,candidate_minus_observed=p-val,rival_minus_observed=r-val))
js('event-traces.json',events);csvwrite('issued.csv',issues);csvwrite('scores.csv',rows)
by={s:sum(r['issued_histories'] for r in issues if r['status']==s) for s in ['returned','missed_return','exhausted_record']}
tol=reg['tolerance']
metrics=dict(history_counts=by,cohorts=len(issues),returned_cohorts=len(rows),candidate_pass=sum(abs(r['candidate_minus_observed'])<=tol for r in rows),rival_pass=sum(abs(r['rival_minus_observed'])<=tol for r in rows),candidate_worst=max(rows,key=lambda r:abs(r['candidate_minus_observed'])),rival_worst=max(rows,key=lambda r:abs(r['rival_minus_observed'])),minimum=min(r['observed'] for r in rows),maximum=max(r['observed'] for r in rows))
js('metrics.json',metrics)
series=['observed','candidate','rival'];lo=min(r[s] for s in series for r in rows);hi=max(r[s] for s in series for r in rows)
margin=(hi-lo or 1)*.12;lo-=margin;hi+=margin
x=lambda i:140+i*53;y=lambda v:196-(v-lo)*126/(hi-lo)
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 650 258"><rect width="650" height="258" fill="white"/><g font-family="sans-serif" font-size="12" fill="#152932">',f'<text x="13" y="22">{k} · {reg["units"]}</text>',f'<text x="59" y="80">{hi:.4g}</text><text x="59" y="191">{lo:.4g}</text>','<path d="M118 67V199H561" stroke="#879ba2" fill="none"/><text x="150" y="241">Returned cohorts in the archived case order</text>']
for i,(name,col) in enumerate(zip(series,['#112830','#008cad','#bd501e'])):
    svg.append(f'<text x="{125+142*i}" y="49" fill="{col}">{name}</text>')
    for j,r in enumerate(rows):
        xx,yy=x(j),y(r[name])
        if i==0: svg.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="5" stroke="{col}" fill="none"/>')
        if i==1: svg.append(f'<path d="M{xx-3:.1f} {yy:.1f}h6" stroke="{col}" stroke-width="2"/>')
        if i==2: svg.append(f'<path d="M{xx:.1f} {yy-3:.1f}v6" stroke="{col}" stroke-width="2"/>')
svg.append('</g></svg>');Path('figure.svg').write_text('\n'.join(svg)+'\n')
