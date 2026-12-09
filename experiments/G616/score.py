import csv, json
from pathlib import Path
from html import escape
import numpy as np
from model import acquire

protocol=json.loads(Path('inputs.json').read_text())
forecast=json.loads(Path('forecasts.json').read_text())
rng=np.random.Generator(np.random.PCG64(protocol['seed']))
rows=[]
raw={}
for case in protocol['cases']:
    actual,records=acquire(case,rng)
    raw[case['name']]=records
    forecast_row=forecast[case['name']]
    for i,value in enumerate(actual):
        c,r=forecast_row['candidate'][i],forecast_row['rival'][i]
        tol=case['tolerance'][i]
        rows.append({'case':case['name'],'role':case['role'],'channel':protocol['channels'][i],
                     'observed':float(value),'candidate':c,'rival':r,'tolerance':tol,
                     'candidate_pass':bool(abs(value-c)<=tol),'rival_pass':bool(abs(value-r)<=tol)})
Path('records.json').write_text(json.dumps(raw,indent=2)+'\n')
with open('scores.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0])
    w.writeheader()
    w.writerows(rows)
tested=[x for x in rows if x['role']=='held out']
witness=max(tested,key=lambda x: abs(x['observed']-x['rival'])/x['tolerance'])
cpass=sum(x['candidate_pass'] for x in tested)
rpass=sum(x['rival_pass'] for x in tested)
def fmt(x): return f'{x:.8g}'
finding=(f"At {witness['case']}, {witness['channel']} was {fmt(witness['observed'])}; "
         f"the candidate predicted {fmt(witness['candidate'])} and the rival {fmt(witness['rival'])}. "
         f"The candidate met {cpass}/{len(tested)} held-out channel bounds and the rival {rpass}/{len(tested)}.")
summary={k:protocol[k] for k in ['id','title','kind','assumptions']}
summary.update(finding=finding,heldout_channel_count=len(tested),candidate_pass=cpass,rival_pass=rpass)
Path('summary.json').write_text(json.dumps(summary,indent=2)+'\n')
lines=['# '+protocol['id']+' · '+protocol['title'],'',finding.replace('; ',' and '),'',protocol['meaning'],'',
       'The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).','','| Case | Channel | Measured | Candidate | Rival | Bound |','|---|---|---:|---:|---:|---:|']
for x in rows:
    lines.append('| '+' | '.join([x['case'],x['channel']]+[fmt(x[k]) for k in ['observed','candidate','rival','tolerance']])+' |')
lines+=['','## Scope','',protocol['assumptions'],'','## Replay','','Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.']
Path('result.md').write_text('\n'.join(lines)+'\n')
# Each channel gets its own horizontal axis; calibrations and holdouts share that scale.
W=880
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="880" height="HEIGHT" role="img"><rect width="100%" height="100%" fill="white"/>',
    '<g font-family="sans-serif" fill="#16293c"><text x="16" y="27">'+escape(protocol['id']+' · '+protocol['title'])+'</text>',
    '<text x="16" y="52" font-size="13">Observed ● (blue)     Candidate | (green)     Rival × (red)</text>']
y=80
for chan in protocol['channels']:
    grp=[r for r in rows if r['channel']==chan]
    values=[r[k] for r in grp for k in ('observed','candidate','rival')]
    low,hi=min(values),max(values)
    pad=max((hi-low)*.07,.002)
    lo,up=low-pad,hi+pad
    def px(v):return 285+550*(v-lo)/(up-lo)
    svg.append(f'<text x="16" y="{y}" font-size="14">{escape(chan)} · scale {lo:.3g} to {up:.3g}</text>')
    for r in grp:
        y+=25
        a,b,d=(px(r[k]) for k in ('observed','candidate','rival'))
        svg.append(f'<text x="26" y="{y+4}" font-size="12">{escape(r["case"])}</text><path d="M285 {y}H835" stroke="#ddd"/><circle cx="{a:.4f}" cy="{y}" r="4" fill="#1874af"/><path d="M{b:.4f} {y-8}v16" stroke="#00845a" stroke-width="2"/><path d="M{d-4:.4f} {y-4}l8 8m0 -8l-8 8" stroke="#bd3d39" stroke-width="2"/>')
    y+=32
svg.append('</g></svg>')
Path('figure.svg').write_text(('\n'.join(svg)+'\n').replace('HEIGHT',str(y)))
