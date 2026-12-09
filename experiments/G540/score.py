import json,csv,math
from pathlib import Path
import numpy as np
import apparatus as mod
def save(n,v):Path(n).write_text(json.dumps(v,indent=2,sort_keys=True,allow_nan=False)+'\n')
def main():
 d=json.loads(Path('design.json').read_text());f=json.loads(Path('forecasts.json').read_text());raw={};rows=[]
 for c in d['cases']:
  k=c['label'];P=f[k];rng=np.random.default_rng(c['seed']);pred,rival,info=mod.measure(d['id'],c,True)
  n=d['n'];empty=rng.binomial(n,d['empty']);relay=rng.binomial(n-empty,d['loss']);live=n-empty-relay
  p=info.get('p_gate',1.) if c['gate']>=info.get('rendezvous',c.get('D',1)) else 0.
  hit=int(rng.binomial(live,p));other=live-hit
  record=dict(issued=n,returned=hit,exhausted=int(empty),missed_relay=int(relay),no_trigger_or_missed_gate=int(other),evaluator=info)
  q=dict(case=k,candidate=P['candidate'],rival=P['rival'],status='read' if hit else 'no return',observed='',candidate_error='',rival_error='',sigma=P['sigma'],low95='',high95='',candidate_in='',rival_in='')
  if hit:
   b=rng.normal(0,d['bias']);noise=d['noise']
   if d['mode']=='sign':
    plus=int(rng.binomial(hit,np.clip((1+pred+b)/2,0,1)));obs=2*plus/hit-1;record.update(plus=plus,minus=hit-plus,signed_per_issue=(2*plus-hit)/n)
   else:
    # A sufficient statistic for independent Gaussian reads from a shared physical setting.
    if 'mark_values' in info:
     mark_counts=rng.multinomial(hit,info['terminal_mark_probability']);sample=float(mark_counts@np.array(info['mark_values'])/hit);record['returned_mark_counts']=mark_counts.tolist()
    else:sample=pred
    obs=float(rng.normal(sample+b,noise/math.sqrt(hit)));record.update(returned_sum=obs*hit,per_issued_sum=obs*hit/n)
   half=1.95996398454*P['sigma'];q.update(observed=obs,candidate_error=P['candidate']-obs,rival_error=P['rival']-obs,low95=obs-half,high95=obs+half,candidate_in=bool(abs(obs-P['candidate'])<=half),rival_in=bool(abs(obs-P['rival'])<=half))
  raw[k]=record;rows.append(q)
 with open('scores.csv','w',newline='') as z:
  w=csv.DictWriter(z,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 save('records.json',raw);r=next(s for s in rows if s['case']==d['witness']);hold=[s for s in rows if s['case']!=d['cases'][0]['label'] and s['status']=='read']
 s=dict(id=d['id'],title=d['title'],unit=d['unit'],witness=d['witness'],observed=r['observed'],candidate=r['candidate'],rival=r['rival'],low=r['low95'],high=r['high95'],candidate_in=r['candidate_in'],rival_in=r['rival_in'],heldout=len(hold),cp=sum(int(q['candidate_in']) for q in hold),rp=sum(int(q['rival_in']) for q in hold),counts={j:sum(v[j] for v in raw.values()) for j in ('issued','returned','exhausted','missed_relay','no_trigger_or_missed_gate')})
 save('summary.json',s)
 Path('result.md').write_text(f"# {d['id']} · {d['title']}\n\nAt {s['witness']} the instrument read {s['observed']:.9g} {d['unit']}, with the registered marginal 95% interval [{s['low']:.9g}, {s['high']:.9g}]. The candidate forecast was {s['candidate']:.9g}, the rival {s['rival']:.9g}. Across {s['heldout']} readable held-out settings, {s['cp']} candidate and {s['rp']} rival forecasts fall in their respective intervals. The control, unread cases, and actual counts remain in the branch ledger. Test sizes refer to simulated choices; the shared-setting bias limits the benefit of further samples.\n\n{d['assumptions']}\n\n[Signed residuals and intervals](scores.csv) · [Counts and physical traces](records.json) · [Protocol](protocol.md)\n\n![Measurements with 95% error bars](figure.svg)\n")
 xx=[z for z in rows if z['status']=='read'];v=[z[k] for z in xx for k in ('low95','high95','candidate','rival')];lo=min(v);hi=max(v);Y=lambda z:145-110*(z-lo)/(hi-lo or 1)
 parts=['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="200"><rect width="720" height="200" fill="white"/>',f'<text x="10" y="18">{d["id"]} · {d["unit"]} · 95% intervals</text>']
 for i,q in enumerate(xx):
  x=40+i*630/(len(xx)-1);parts.append(f'<path d="M{x:.2f} {Y(q["low95"]):.2f} V{Y(q["high95"]):.2f}" stroke="#226f85" stroke-width="3"/><circle cx="{x:.2f}" cy="{Y(q["candidate"]):.2f}" r="3" fill="black"/><circle cx="{x:.2f}" cy="{Y(q["rival"]):.2f}" r="3" fill="#cb6f16"/><text x="{x-5:.2f}" y="161" font-size="10">{i+1}</text>')
 parts+=['<text x="20" y="184" font-size="11">Readable preparations in score-table order · Black candidate · Orange rival · Blue measurement interval</text></svg>'];Path('figure.svg').write_text('\n'.join(parts)+'\n')
if __name__=='__main__':main()
