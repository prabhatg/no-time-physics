import csv, json, sys, math
from pathlib import Path
from html import escape
from instrument import read
def dump(p,x): Path(p).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
config=json.loads(Path('design.json').read_text())
mode=config['mode']; name=config['id']
forecast=json.loads(Path('forecasts.json').read_text())
raw=[]; scores=[]
for i,(case,f) in enumerate(zip(config['cases'],forecast)):
    y,log=read(mode,case['apparatus'],config['seed']+i)
    raw.append(dict(case=case['name'],**log))
    for j,(v,c,r) in enumerate(zip(y,f['candidate'],f['rival'])):
        abstain=mode=='layers' and c==-1
        tol=config['tol'][j]; label=config['labels'][j]
        scores.append(dict(case=case['name'],role=case['role'],reading=label,
                           observed=v,candidate=c,rival=r,threshold=tol,
                           candidate_status='unidentified' if abstain else 'pass' if abs(v-c)<=tol else 'miss',
                           rival_status='pass' if abs(v-r)<=tol else 'miss'))
dump('acquisition.json',raw)
with open('scores.csv','w') as out:
    w=csv.DictWriter(out,fieldnames=scores[0]);w.writeheader();w.writerows(scores)
held=[s for s in scores if s['role']=='held out']
focus=next(s for s in held if s['case']==config['focus'])
cpass=sum(s['candidate_status']=='pass' for s in held)
rpass=sum(s['rival_status']=='pass' for s in held)
finding=f"In {focus['case']}, {focus['reading']} read {focus['observed']:.7g}; the frozen candidate predicted {focus['candidate']:.7g} and the rival {focus['rival']:.7g}. Across {len(held)} held-out readings, {cpass} met the candidate limit and {rpass} the rival limit."
summary=dict(id=name,title=config['title'],kind='simulation',finding=finding,assumptions=config['assumptions'],interpretation=config['interpretation'],candidate_pass=cpass,rival_pass=rpass,num_heldout=len(held),batch=config['batch'])
dump('summary.json',summary)
md=[f"# {name} · {config['title']}",'',finding,'',config['interpretation'],'',config['assumptions'],'',
    '| Case | Role | Observable | Candidate | Rival | Reading | Candidate / rival |','|---|---|---|---:|---:|---:|---|']
for s in scores: md.append(f"| {s['case']} | {s['role']} | {s['reading']} | {s['candidate']:.8g} | {s['rival']:.8g} | {s['observed']:.8g} | {s['candidate_status']} / {s['rival_status']} |")
md.extend(['','The deterministic preparations are shared across related studies. Each row represents its stated instrument or independent seeded ensemble. Control cases are excluded from held-out counts. See protocol.md, acquisition.json, and scores.csv.'])
Path('result.md').write_text('\n'.join(md)+'\n')
# Plot signed residuals in each observable's frozen tolerance units. Exact values in scores.csv.
rows=[s for s in scores if s['candidate_status']!='unidentified']
scale=max(1.,max(abs(s[k]-s['observed'])/s['threshold'] for s in rows for k in ('candidate','rival')))
ht=92+24*len(rows)
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 970 {ht}"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="12" fill="#111"><text x="12" y="21">{escape(name+" · "+config["title"])}</text><text x="12" y="44">Signed forecast minus reading in threshold units. Blue circle: candidate. Orange triangle: rival.</text>',f'<text x="374" y="63">{-scale:.3g}</text><text x="628" y="63">0</text><text x="875" y="63">+{scale:.3g}</text>']
for i,s in enumerate(rows):
    y=85+24*i
    svg.append(f'<text x="12" y="{y}">{escape(s["case"]+" / "+s["reading"])}</text><path d="M380 {y-4}H880" stroke="#ccc"/><path d="M630 {y-9}v10" stroke="#333"/>')
    x=630+249*(s['candidate']-s['observed'])/s['threshold']/scale
    z=630+249*(s['rival']-s['observed'])/s['threshold']/scale
    svg.append(f'<circle cx="{x}" cy="{y-7}" r="4" fill="#146ca5"/><path d="M{z} {y-4}l-4 7h8z" fill="#cd661d"/>')
svg.append('</g></svg>')
Path('figure.svg').write_text(''.join(svg)+'\n')
