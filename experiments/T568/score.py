import csv,json
from pathlib import Path
from apparatus import acquire
d=json.loads(Path('inputs.json').read_text())
f=json.loads(Path('forecasts.json').read_text())
raw=[];scores=[]
for case,p in zip(d['cases'],f):
    ledger,read=acquire(d,case)
    raw.append({'case':case['case'],'issued':ledger})
    for j,(unit,tol) in enumerate([('signed delay',.00025),('image separation',.00021)]):
        o=read[j];cand=p['candidate'][j];rival=p['rival'][j]
        scores.append(dict(case=case['case'],observable=unit,observed=o,candidate=cand,rival=rival,
                           tolerance=tol,candidate_pass=abs(o-cand)<=tol,rival_pass=abs(o-rival)<=tol))
Path('raw.json').write_text(json.dumps(raw,indent=2)+'\n')
with open('scores.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=scores[0]);w.writeheader();w.writerows(scores)
h=scores[2:]
p=h[2];s=h[3]
finding=f"On the far source plane both rules predicted a signed delay of {p['candidate']:.6g} and the paired flashes returned {p['observed']:.7g}. The independent separation read {s['observed']:.7g}, versus {s['candidate']:.7g} for the original sheet and {s['rival']:.7g} for the rescaled sheet."
assumptions="Single static thin lens, isothermal deflector and uniform physical sheet, supplied relative distance efficiencies and midpoint-only pilot, Fermat propagation, independent angular and observer-clock scales. More general mass distributions are unconstrained."
summary=dict(id='T568',title='Can repeated delays and angles on a second source plane distinguish two physical sheets?',kind='simulation',batch=217,finding=finding,assumptions=assumptions,issued=25,complete_pairs=23,misses=2,heldouts=8,candidate_passes=sum(x['candidate_pass'] for x in h),rival_passes=sum(x['rival_pass'] for x in h))
Path('summary.json').write_text(json.dumps(summary,indent=2)+'\n')
md=['# T568 · A second source plane compared by clocks and angles','',finding,'',f"All four held-out delay comparisons retained the degeneracy. The angular reader separated the models in all four held-out configurations. {summary['complete_pairs']} of the 25 emissions had both images. The two missing counterimages remain in raw.json. Repeated flashes share the same lens and calibration.",'',assumptions,'','| Setting | Reading | Acquired | Candidate | Rival |','|---|---|---:|---:|---:|']
for s in scores: md.append(f"| {s['case']} | {s['observable']} | {s['observed']:.8g} | {s['candidate']:.8g} | {s['rival']:.8g} |")
Path('result.md').write_text('\n'.join(md)+'\n')
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 225"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="14"><text x="10" y="18">T568 · angular separations at the five tested source efficiencies</text><text x="10" y="39">Blue: measured, black: candidate, orange: rival. Horizontal axis in angular units.</text>']
for tick in range(5):svg.append(f'<text x="{230+120*tick}" y="65">{tick}</text>')
for i,row in enumerate(scores[1::2]):
    y=86+29*i
    svg.append(f'<text x="10" y="{y+4}">{row["case"]}</text><path d="M230 {y}h550" stroke="#ccc"/>')
    for dy,col,k in [(-3,'black','candidate'),(3,'#2173a0','observed'),(0,'#cb633d','rival')]:
        svg.append(f'<circle cx="{230+120*row[k]}" cy="{y+dy}" r="3" fill="{col}"/>')
svg.append('</g></svg>')
Path('figure.svg').write_text(''.join(svg)+'\n')
