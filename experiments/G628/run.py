"""Read a registered comparison, acquire returns, and save every case."""
from pathlib import Path
from xml.sax.saxutils import escape
import csv, json, math, sys
from apparatus import forecast, acquire

def read(path): return json.loads(Path(path).read_text())
def save(path, value): Path(path).write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')
spec=read('inputs.json')
kind=spec['kind']
if sys.argv[1]=='freeze':
    save('forecast.json',[dict(case=d['name'],candidate=forecast(spec,d,False),rival=forecast(spec,d,True)) for d in spec['cases']])
    sys.exit()
assert sys.argv[1]=='score'
frozen=read('forecast.json')
rows=[]
details=[]
for d,f in zip(spec['cases'],frozen,strict=True):
    assert d['name']==f['case']
    m,meta=acquire(spec,d)
    details.append(dict(case=d['name'],**meta))
    c,r=f['candidate'],f['rival']
    threshold=spec['tolerance']
    tc=meta.get('candidate_bound',threshold)
    tr=meta.get('rival_bound',threshold)
    diff=lambda v: None if m is None else m-v
    rows.append(dict(case=d['name'],purpose=d.get('purpose','holdout'),observable=spec['unit'],candidate=c,rival=r,measured=m,
                     candidate_residual=diff(c),rival_residual=diff(r),candidate_limit=tc,rival_limit=tr,
                     candidate_pass=None if m is None else abs(diff(c))<=tc,rival_pass=None if m is None else abs(diff(r))<=tr))
save('instrument.json',details)
with open('scores.csv','w',newline='') as out:
    w=csv.DictWriter(out,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
held=[r for r in rows if r['purpose']=='holdout' and r['measured'] is not None]
best=max(held,key=lambda x:abs(x['rival_residual'])/x['rival_limit'])
def fmt(x):return format(x,'.9g')
counts=[sum(r[k] for r in held) for k in ['candidate_pass','rival_pass']]
finding=f"{best['case']}: instrument {fmt(best['measured'])}, candidate {fmt(best['candidate'])}, rival {fmt(best['rival'])} {spec['unit']}. Candidate {counts[0]}/{len(held)}, rival {counts[1]}/{len(held)} within the registered bounds on returned held-out cases."
save('summary.json',dict(id=spec['id'],title=spec['title'],kind=kind,finding=finding,assumptions=spec['assumptions'],issued=len(rows),misses=sum(r['measured'] is None for r in rows),heldouts=len(held),candidate_passes=counts[0],rival_passes=counts[1]))
Path('result.md').write_text(f"# {spec['id']} · {spec['title']}\n\n{finding}\n\n{spec['interpretation']}\n\n{spec['assumptions']}\n\nThe instrument log contains the measured inputs, controls and missing-gate statuses. Scores and predictions are in the accompanying CSV and JSON. Run `./replay.sh` from this directory.\n")
# One linear axis per row keeps both predictions and the reading visible at different scales.
out=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="%d" viewBox="0 0 920 %d">'%((104+55*len(rows),)*2),'<rect width="100%" height="100%" fill="white"/>','<g font-family="sans-serif" fill="#182a3b">',f'<text x="20" y="26" font-size="17">{escape(spec["id"]+" · "+spec["title"])}</text>',f'<text x="20" y="53" font-size="13">Readings in {escape(spec["unit"])} · candidate blue square, rival orange cross, instrument black circle · individual row scales</text>']
for i,row in enumerate(rows):
    y=87+55*i
    out.append(f'<text x="20" y="{y}">{escape(row["case"])}</text>')
    if row['measured'] is None:
        out.append(f'<text x="340" y="{y}">No gate return</text>');continue
    a,b,c=[row[k] for k in ['candidate','rival','measured']];lo,hi=min(a,b,c),max(a,b,c)
    pad=max((hi-lo)*.18,abs(hi)*1e-7,1e-9);lo-=pad;hi+=pad
    pos=lambda v:340+520*(v-lo)/(hi-lo)
    out.append(f'<path d="M340 {y}H860" stroke="#a4abb0"/><text x="320" y="{y+20}" font-size="11">{lo:.5g}</text><text x="835" y="{y+20}" font-size="11">{hi:.5g}</text>')
    x=pos(b);out.append(f'<path d="M{x-5} {y-6}l10 12m0 -12l-10 12" stroke="#c4571c" stroke-width="3"/>')
    out.append(f'<rect x="{pos(a)-5}" y="{y-8}" width="10" height="10" fill="#467ab2"/><circle cx="{pos(c)}" cy="{y+4}" r="4" fill="#122222"/>')
Path('figure.svg').write_text(''.join(out+['</g></svg>'])+'\n')
