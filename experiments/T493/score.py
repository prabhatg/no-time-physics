import csv,json
from pathlib import Path
from xml.sax.saxutils import escape
from model import score,observe
def load(f):return json.loads(Path(f+'.json').read_text())
def write(f,x):Path(f+'.json').write_text(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n')
spec=load('design');cases=load('cases');cal=load('calibration');fc=load('forecasts')
raw=[];rows=[]
for s in cases:
    k=s['label']; pred=fc[k]; status='missed return' if s['return_budget']<s['required_gate'] else ('exhausted record' if s['free_slots']==0 else 'returned')
    row=dict(label=k,status=status,candidate=pred[0],rival=pred[1],observed=None,signed_error=None,rival_signed_error=None,refinement=None)
    for i,mode in enumerate(('candidate','rival')):
        assert abs(score(spec['kind'],s,cal,mode)-pred[i])<1e-10, 'forecast reproduction'
    if status=='returned':
        val,details=observe(spec['kind'],s,cal)
        ref,_=observe(spec['kind'],s,cal,True)
        val=float(val);ref=float(ref)
        row.update(observed=val,signed_error=pred[0]-val,rival_signed_error=pred[1]-val,refinement=ref-val)
        raw.append(dict(label=k,apparatus=details))
    rows.append(row)
write('instrument',raw)
with open('scores.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
r=[x for x in rows if x['status']=='returned']; tol=spec['tolerance']
stats={t:sum(v['status']==t for v in rows) for t in ('returned','missed return','exhausted record')};stats['issued']=len(rows)
stats['candidate_outside']=sum(abs(v['signed_error'])>tol for v in r);stats['rival_outside']=sum(abs(v['rival_signed_error'])>tol for v in r)
for key in ('signed_error','rival_signed_error','refinement'):
    witness=max(r,key=lambda v:abs(v[key]));stats['max_abs_'+key]=abs(witness[key]);stats['witness_'+key]=witness['label']
write('summary',stats)
scale=max(.001,stats['max_abs_signed_error'],stats['max_abs_rival_signed_error'])*1.06;h=74+24*len(r)
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="740" height="{h}"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="13"><text x="8" y="19">{spec["id"]} signed forecast minus observed ({escape(spec["units"])})</text><text x="8" y="40">Blue circle: candidate. Red square: rival. Horizontal axis spans ±{scale:.4g}.</text>']
for i,v in enumerate(r):
    y=65+24*i;xs=[445+260*v[k]/scale for k in ('signed_error','rival_signed_error')]
    svg.append(f'<text x="8" y="{y+3}">{escape(v["label"])}</text><path d="M185 {y}h520 M445 {y-6}v12" stroke="#aaa"/><rect x="{xs[1]-4:.3f}" y="{y-4}" width="8" height="8" fill="#b7462a"/><circle cx="{xs[0]:.3f}" cy="{y}" r="3" fill="#186288"/>')
Path('figure.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
