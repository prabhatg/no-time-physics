#!/usr/bin/env python3
import csv
import json
import sys
from pathlib import Path
from html import escape

import numpy as np
import apparatus

D=json.loads(Path("design.json").read_text())
I=D["id"];names=D["channels"];cases=D["cases"]

def normal(x):
    if isinstance(x,(int,np.integer)):return int(x)
    if isinstance(x,(float,np.floating)):
        if not np.isfinite(x): raise ArithmeticError("nonfinite reading")
        return round(float(x),12) or 0.
    if isinstance(x,(list,tuple)):return [normal(v) for v in x]
    if isinstance(x,dict):return {str(k):normal(v) for k,v in x.items()}
    return x

def save(f,v):Path(f).write_text(json.dumps(normal(v),indent=2,sort_keys=True,allow_nan=False)+'\n')

def predictions():return [{'case':x['case'],'candidate':list(p),'rival':list(q)} for x in cases for p,q in [apparatus.forecast(I,x)]]
if sys.argv[-1]=='freeze':
    save('forecasts.json',predictions())
    raise SystemExit
P=json.loads(Path('forecasts.json').read_text())
assert normal(predictions()) == P
records=[]; scores=[]
for x,f in zip(cases,P,strict=True):
    observed,raw=apparatus.observe(I,x)
    records.append({'case':x['case'],'raw':raw,'observed':observed})
    for n,y,c,r in zip(names,observed,f['candidate'],f['rival'],strict=True):
        y=float(y)
        assert np.isfinite(y)
        scores.append(dict(case=x['case'],role=x['role'],channel=n,candidate=c,rival=r,reading=y,candidate_error=c-y,rival_error=r-y))
save('data.json',records)
with open('scores.csv','w',newline='') as out:
    w=csv.DictWriter(out,fieldnames=scores[0]);w.writeheader();w.writerows(normal(scores))
hold=[s for s in scores if s['role']=='held out']
worst=max(hold,key=lambda s:abs(s['rival_error']))
ce=max(abs(s['candidate_error']) for s in scores)
tol=D['tolerance']
cm=sum(abs(s['candidate_error'])>tol for s in scores);rm=sum(abs(s['rival_error'])>tol for s in scores)
find=(f"At {worst['case']}, {worst['channel']} was {worst['reading']:.8g}. "
      f"The candidate predicted {worst['candidate']:.8g} and the rival predicted {worst['rival']:.8g}. "
      f"Across {len(cases)} configured preparations, {cm} candidate and {rm} rival channel readings exceeded the tolerance.")
if not rm:find+=" Both descriptions survive this instrument."
save('summary.json',dict(id=I,title=D['title'],kind='simulation',finding=find,assumptions=D['assumptions'],readings=len(scores),configurations=len(cases),candidate_misses=cm,rival_misses=rm,worst_heldout=worst))
lines=[f"# {I} · {D['title']}","",find,"",D['scope'],"",f"{len(cases)} deterministic ensemble configurations were issued and all returned. Each case is a different preparation, not a finite photon or atom count. Shared preparations and channels are correlated. The criterion on absolute residuals was {tol:g} in each channel's units. The largest absolute candidate error was {ce:.3g}.",'','| Preparation | Channel | Candidate | Rival | Reading |','|---|---|---:|---:|---:|']
for s in scores:lines.append(f"| {s['case']} | {s['channel']} | {s['candidate']:.8g} | {s['rival']:.8g} | {s['reading']:.8g} |")
lines+=['','[Physical assumptions and instrument design](protocol.md) · [Frozen forecasts](forecasts.json) · [Raw readings](data.json) · [Signed residuals](scores.csv) · [Comparison figure](figure.svg)','']
Path('result.md').write_text('\n'.join(lines))
# Per-channel scaling avoids mixing unlike units. Color and symbol both identify models.
H=95+57*len(scores)
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="870" height="{H}" viewBox="0 0 870 {H}"><rect width="100%" height="100%" fill="white"/>','<g font-family="sans-serif" fill="#17232d">',f'<text x="12" y="24" font-size="15">{escape(I+" · "+D["title"])}</text>','<text x="12" y="51" font-size="13">● reading   │ candidate   × rival    ·    Scale shown for each channel</text>']
for n,s in enumerate(scores):
    domain=[r[k] for r in scores if r['channel']==s['channel'] for k in ('candidate','rival','reading')]
    lo=min(min(domain),0.);hi=max(domain);span=hi-lo if hi>lo else 1.
    X=lambda k:320+475*(s[k]-lo)/span
    y=79+n*57
    svg.extend([f'<text x="12" y="{y}" font-size="12">{escape(s["case"]+" · "+s["channel"])}</text>',f'<line x1="320" x2="795" y1="{y+10}" y2="{y+10}" stroke="#ccd3d8"/>',f'<text x="320" y="{y+30}" font-size="11">{lo:.3g}</text><text x="795" y="{y+30}" text-anchor="end" font-size="11">{hi:.3g}</text>',f'<circle cx="{X("reading")}" cy="{y+10}" r="5" fill="#246875"/>',f'<path d="M {X("candidate")} {y+1} v18" stroke="#3245ad" stroke-width="2"/>',f'<path d="M {X("rival")-4} {y+6} l8 8 m0 -8 l-8 8" stroke="#bc4a2f" stroke-width="2"/>'])
Path('figure.svg').write_text('\n'.join(svg+['</g></svg>','']))
