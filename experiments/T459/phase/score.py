import csv,json,math
from pathlib import Path
def load(s):
    with open('phase/'+s,newline='') as f:return list(csv.DictReader(f))
a=load('forecasts.csv');b=load('readings.csv')
raw={}
rows=[]
for u,v in zip(a,b,strict=True):
    key=u['case'],u['channel']
    assert key==(v['case'],v['channel']) and key not in raw
    val=float(v['observed']);raw[key]=val
    rows.append({**u,**v,'candidate_error':float(u['candidate'])-val,'rival_error':float(u['rival'])-val})
with open('phase/scores.csv','w',newline='') as f:
    wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
cases=json.loads(Path('phase/cases.json').read_text())
for c in cases:
    assert abs(sum(raw[c['name'],s] for s in ['returned','no_exchange','missed','exhausted'])-1)<2e-7
absolute=lambda k:max(abs(float(r[k])) for r in rows)
assert absolute('candidate_error')<2e-7 and absolute('refinement')<2e-7 and absolute('unreturned_tail_bound')<2e-14
def value(name,key):return raw[name,key]
source=['# T459 extension · Internal phase at a first material exchange','',
        'Readings are exact-population synthetic expectations evaluated by numerical integration. The X and Y columns are phase components multiplied by the probability of receiving the first exchange on a writable record. The same convention applies to marked span.','','| Preparation | Returned | No exchange | Missed | Exhausted | X per issue | Y per issue | Span per issue |','|---|---:|---:|---:|---:|---:|---:|---:|']
for c in cases:
    n=c['name'];source.append('| '+n+' | '+' | '.join(f'{value(n,k):.8g}' for k in ('returned','no_exchange','missed','exhausted','in_phase','quadrature','span'))+' |')
sep=[r for r in rows if r['channel'] in ('in_phase','quadrature') and abs(r['rival_error'])>.005]
source+=['',f"All {len(rows)} registered forecasts agreed with the independent time-domain evaluator within {absolute('candidate_error'):.3g}. The largest tolerance-refinement change was {absolute('refinement'):.3g}. The phase-lock rival missed {len(sep)} quadratures by more than 0.005.",'',
        'The shared-debit mark does not depend on spectator phase. A barrier change alters which preparations return. In this first-event model both directional rates scale together before any reaction, so the conditional tip span is invariant under the barrier-only change. The cold-recoil preparation tests a different initial occupation and loaded span. The fixed-gap intervention measures the relative phase-to-reaction scale, whereas co-rescaling the gap leaves the unresolved overall time unit free.','','[Prospective protocol](protocol.md) · [Complete signed errors](scores.csv) · [Raw flux and refinement](readings.csv)']
Path('phase/result.md').write_text('\n'.join(source)+'\n')
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="390"><title>T459 first-exchange phase per issued preparation</title><rect width="640" height="390" fill="white"/><g font-family="sans-serif" font-size="13" fill="#182737"><text x="16" y="24">First-exchange phase per issued preparation</text><text x="16" y="47">Blue circle: X. Orange square: Y. Units: normalized polarization.</text>']
for i,c in enumerate(cases):
    name=c['name'];y=75+27*i
    x=220+380*raw[name,'in_phase'];q=220+380*raw[name,'quadrature']
    parts+=[f'<text x="16" y="{y+4}">{name}</text><circle cx="{x}" cy="{y}" r="4" fill="#136e9c"/><rect x="{q-3}" y="{y-3}" width="6" height="6" fill="#c56f26"/>']
for v in (0,.5,1):parts.append(f'<text x="{220+380*v}" y="374">{v:g}</text>')
Path('phase/figure.svg').write_text('\n'.join(parts)+'</g></svg>\n')
