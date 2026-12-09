import csv
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape
import sys
import numpy as np
import physics
def read(path):return json.loads(Path(path).read_text())
def save(path,info):Path(path).write_text(json.dumps(info,indent=2,sort_keys=True,allow_nan=False)+'\n')
cfg=read('inputs.json');study=cfg['id'];cases=cfg['cases'];kind=cfg['kind'];emp=kind=='published measurement'
def estimates(c):
    if emp:return physics.pred(study,c)
    return [physics.forecast(study,c,r) for r in [False,True]]
if sys.argv[1]=='forecast':
    save('forecasts.json',[dict(label=c['label'],candidate=p,rival=r) for c in cases for p,r in [estimates(c)]])
    sys.exit(0)
forecasts=read('forecasts.json')
records=[]; scores=[]
if emp:
    allstat=physics.rows(study,cases);save('covariance.json',allstat)
for i,(c,f) in enumerate(zip(cases,forecasts)):
    if emp:
        y=c['value'];meta={'published_stat':c['stat'],'published_sys':c['sys'],'fit':c['label']}
        se=math.sqrt(allstat['candidate_residual_covariance'][i][i]);sr=math.sqrt(allstat['rival_residual_covariance'][i][i])
    else:
        y,meta=physics.observe(study,c,cfg['seed']+i) if hasattr(physics,'observe') else physics.measure(study,c,cfg['seed']+i)
        se=meta['mc_se'];sr=se
    records.append(dict(label=c['label'],**meta))
    tol=(1.96*se if emp else cfg['tol']);tr=(1.96*sr if emp else cfg['tol'])
    scores.append(dict(label=c['label'],observed=y,candidate=f['candidate'],rival=f['rival'],se=se,
                       candidate_error=f['candidate']-y,rival_error=f['rival']-y,
                       candidate_pass=abs(f['candidate']-y)<=tol,rival_pass=abs(f['rival']-y)<=tr))
save('readings.json',records)
with open('scores.csv','w',newline='') as out:
    wr=csv.DictWriter(out,fieldnames=scores[0].keys());wr.writeheader();wr.writerows(scores)
n=len(scores); misses=sum(not r['candidate_pass'] for r in scores);rm=sum(not r['rival_pass'] for r in scores)
best=max(scores,key=lambda r:abs(r['candidate_error']/max(r['se'],1e-12)) if emp else abs(r['rival_error']))
finding=f"{best['label']} read {best['observed']:.7g} (standard uncertainty {best['se']:.3g}), with candidate {best['candidate']:.7g} and rival {best['rival']:.7g}. Candidate missed {misses}/{n} and rival {rm}/{n} registered component bounds."
if emp:
    finding+=f" Covariance-weighted candidate chi-square {allstat['candidate_chi2']:.4g} and rival {allstat['rival_chi2']:.4g} on {n} degree(s) of freedom."
save('summary.json',dict(id=study,title=cfg['title'],kind=kind,finding=finding,assumptions=cfg['assumptions'],candidate_misses=misses,rival_misses=rm))
lines=['# '+study+' · '+cfg['title'],'',finding,'',cfg['interpret'],'','| Configuration | Observed | Candidate | Rival | Standard uncertainty |','|---|---:|---:|---:|---:|']
for r in scores:lines.append('| {} | {:.7g} | {:.7g} | {:.7g} | {:.3g} |'.format(r['label'],r['observed'],r['candidate'],r['rival'],r['se']))
lines+=['','**Physical inputs.** '+cfg['assumptions'],'','See [protocol](protocol.md), [numeric forecasts](forecasts.json), [readings](readings.json) and [scores](scores.csv).']
if emp:lines+=['','[Shared uncertainties and joint score](covariance.json). '+cfg['sources']]
Path('result.md').write_text('\n'.join(lines)+'\n')
low=min(min(r[k] for k in ('candidate','rival','observed'))-r['se'] for r in scores); high=max(max(r[k] for k in ('candidate','rival','observed'))+r['se'] for r in scores)
ran=max(high-low,1e-4);px=lambda v:200+375*(v-low)/ran
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 270" role="img"><title>'+escape(study+' '+cfg['title'])+'</title><rect width="620" height="270" fill="white"/><g font-family="sans-serif" font-size="12" fill="#263547">',f'<text x="15" y="20">{escape(study+" • "+cfg["unit"])}</text>','<text x="15" y="45">Blue circle: observation ± 1 SE • Green line: candidate • Orange line: rival</text>']
for j,r in enumerate(scores):
    yy=75+j*32; y=r['observed'];s=r['se'];svg.extend([f'<text x="12" y="{yy+4}">{escape(r["label"])}</text>',f'<path d="M {px(y-s):.3f},{yy} H {px(y+s):.3f}" stroke="#145da0" stroke-width="2"/>',f'<circle cx="{px(y):.3f}" cy="{yy}" r="3" fill="#145da0"/>'])
    for k,dy,color in [('candidate',-5,'#198754'),('rival',5,'#d66618')]:
        p=px(r[k]);svg.append(f'<path d="M {p:.3f},{yy+dy-3} v 6" stroke="{color}" stroke-width="3"/>')
svg.extend([f'<text x="195" y="245">{low:.3g}</text><path d="M200 227h375" stroke="#52616b"/><text x="552" y="245">{high:.3g}</text>','</g></svg>'])
Path('figure.svg').write_text(''.join(svg)+'\n')
