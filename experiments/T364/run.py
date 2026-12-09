"""Freeze synthetic ensemble forecasts, or independently score the frozen file."""
import csv
import gzip
import io
import json
import sys
from pathlib import Path
from math import log
from html import escape
from predict import advance

study=json.loads(Path('study.json').read_text())
quantity=study['observable']
primary=study['primary']
rival=study['rival']

def dump(path,data):
    Path(path).write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')

def number(x):
    return format(x,'.12g')

def forecasts():
    return {c['label']:{law:advance(c,law) for law in {primary,rival}} for c in study['cases']}

def summarize(c,rows):
    keys=list(advance_keys)
    out={k:sum(row['mass']*row[k] for row in rows) for k in keys}
    p0,p1,pb={},{},{}
    for row in rows:
        for book,col in ((p0,'initial'),(p1,'final'),(pb,'read')):
            k=row[col]
            book[k]=book.get(k,0.)+row['mass']
    def entropy(probs):
        return -sum(p*log(p) for p in probs.values())
    out.update(entropy=entropy(p1)-entropy(p0)-c['beta']*out['heat'],memory_entropy=entropy(pb))
    return out

if sys.argv[1]=='forecast':
    dump('forecast.json',forecasts())
    if study['id']=='T364':
        import relaxation
        dump('forecast-transient.json',{c['label']:{law:relaxation.profile(c,law) for law in (primary,rival)} for c in study['cases']})
    sys.exit()

from evaluator import enumerate_paths

def lever_regression():
    case=dict(study['cases'][0],fields=[0,0,0,0],bonds=[0,2,1,1],kicks=[1,2,-1],
              feedback=False,source_spectator=False,repulsion=0)
    witness,=[row for row in enumerate_paths(case) if row['initial']==5 and row['hops']=='1111']
    # Right on 0, right on 2, right on 1, left on 1. Sum +1−1+2−2.
    return witness['current'],witness['phase']
frozen=json.loads(Path('forecast.json').read_text())
if forecasts()!=frozen:
    raise RuntimeError('Recalculated frozen forecast differs; benchmark scoring stopped.')
advance_keys=set(next(iter(frozen.values()))[primary])-{'entropy','memory_entropy'}
scores=[]
witnesses=[]
stream=io.StringIO()
writer=None
for c in study['cases']:
    rows=enumerate_paths(c)
    for row in rows:
        if writer is None:
            writer=csv.DictWriter(stream,['case',*row])
            writer.writeheader()
        writer.writerow({'case':c['label'],**{k:number(v) if isinstance(v,float) else v for k,v in row.items()}})
    # A reduced counter retains the known initial mask, accepted jump count, and
    # terminal closure. Debit rules are exactly those of the paid recorder.
    compatible={}
    for row in rows:
        if row['funded']:
            key=(row['initial'],row['ticks'],row['read'])
            compatible.setdefault(key,[]).append(row)
    for port in ('phase','rod'):
        pair=None
        for key,group in compatible.items():
            lo=min(group,key=lambda r:r[port])
            hi=max(group,key=lambda r:r[port])
            width=hi[port]-lo[port]
            if pair is None or width>pair[0]:
                pair=(width,key,lo,hi)
        if pair:
            width,key,lo,hi=pair
            witnesses.append(dict(case=c['label'],port=port,initial=key[0],jumps=key[1],bit=key[2],
                lower=lo[port],upper=hi[port],radius=width/2,lower_hops=lo['hops'],upper_hops=hi['hops'],
                lower_mass=lo['mass'],upper_mass=hi['mass']))
    answer=summarize(c,rows)
    cols=frozen[c['label']]
    pred=cols[primary][quantity]
    other=cols[rival][quantity]
    if study['rival_mode']=='common_phase':
        other=cols[primary]['common']
    if study['rival_mode']=='blind':
        other=cols[primary]['expwork']
    if study['rival_mode']=='rigid':
        other=sum(c['rests'])
    if study['rival_mode']=='passive_memory':
        other=0.
    if study['rival_mode']=='all_funded':
        other=cols[primary]['return_mass']
    if study['rival_mode']=='postselect_identity':
        other=cols[primary]['conditional_identity_num']/cols[primary]['funded']
    if study['rival_mode']=='one':
        other=1.
    if study['rival_mode']=='signed_current':
        other=0.
    a=dict(case=c['label'],observable=quantity,unit=study['unit'],measured=answer[quantity],candidate=pred,
         competitor=other,err=abs(answer[quantity]-pred),competitor_err=abs(answer[quantity]-other),
         funded=answer['funded'],missed=answer['missed'],exhausted=answer['exhausted'],
         tick_per_issued=answer['clock_paid'],tick_conditional=answer['clock_paid']/answer['funded'],
         phase_per_issued=answer['phase_paid'],phase_conditional=answer['phase_paid']/answer['funded'],
         rod_per_issued=answer['rod_paid'],rod_conditional=answer['rod_paid']/answer['funded'],
         mean_work=answer['work'],mean_heat=answer['heat'],entropy=answer['entropy'],info=answer['info'],
         memory_entropy=answer['memory_entropy'],recorder_heat=answer['recorder'],
         exp_work=answer['expwork'],rival_exp_work=cols[rival]['expwork'],corrected=answer['corrected'],
         funded_exp_work=answer['conditional_identity_num']/answer['funded'],
         max_first_law=max(abs(row['first_law']) for row in rows),
         crooks_max=max((abs(row['log_ratio']-c['beta']*row['work']) for row in rows if row['read']<0),default=0.),
         mass=answer['probability'],npaths=len(rows))
    scores.append(a)
with Path('paths.csv.gz').open('wb') as fp:
    with gzip.GzipFile(filename='',fileobj=fp,mode='wb',mtime=0) as z:
        z.write(stream.getvalue().encode())
with Path('counter-witnesses.csv').open('w') as fp:
    w=csv.DictWriter(fp,witnesses[0]);w.writeheader()
    for a in witnesses:w.writerow({k:number(v) if isinstance(v,float) else v for k,v in a.items()})
with Path('scores.csv').open('w') as fp:
    w=csv.DictWriter(fp,scores[0]);w.writeheader()
    for a in scores:w.writerow({k:number(v) if isinstance(v,float) else v for k,v in a.items()})
q=study['unit']
values=[a[k] for a in scores for k in ('candidate','competitor','measured')]
low,high=min(values),max(values)
if high-low<1e-12:low-=.1;high+=.1
def x(v):return 170+315*(v-low)/(high-low)
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="650" height="250" viewBox="0 0 650 250"><rect width="650" height="250" fill="white"/>',
     '<g font-family="sans-serif" fill="#172634"><text x="16" y="25">'+escape(study['id']+'  '+quantity+' ('+q+')')+'</text>']
for i,a in enumerate(scores):
    y=55+i*31
    svg += [f'<text x="16" y="{y+4}">{escape(a["case"])}</text>',
            f'<line x1="170" x2="485" y1="{y}" y2="{y}" stroke="#ccd2d5"/>',
            f'<circle cx="{x(a["candidate"]):.3f}" cy="{y}" r="6" fill="none" stroke="#036652"/>',
            f'<circle cx="{x(a["measured"]):.3f}" cy="{y}" r="2.7" fill="#132c42"/>',
            f'<path d="M {x(a["competitor"])-3:.3f} {y-4} l 6 8 m -6 0 l 6 -8" stroke="#a94221"/>']
svg += [f'<text x="170" y="188">{low:.4g}</text><text x="468" y="188">{high:.4g}</text>',
        '<text x="16" y="218">Circle: forecast   Dot: independent evaluator   Cross: competing rule</text></g></svg>']
Path('figure.svg').write_text('\n'.join(svg)+'\n')
worst=max(a['err'] for a in scores)
sep=max(a['competitor_err'] for a in scores[1:])
ep=study['expected_separation']
sep_pass=sep>ep if ep else sep<1e-9
ok=worst<1e-9 and sep_pass and all(abs(a['mass']-1)<1e-9 and a['max_first_law']<1e-9 and abs(a['missed']+a['funded']+a['exhausted']-1)<1e-9 and a['crooks_max']<1e-9 for a in scores)
a=max(scores[1:],key=lambda a:a['competitor_err'])
finding=(f"{a['case']} gave {a['measured']:.8g} {q} per "+study['denominator']+
         f"; the registered competitor gave {a['competitor']:.8g} (absolute difference {a['competitor_err']:.6g}).")
transient=[]
if study['id']=='T364':
    import relaxation
    transient_forecast=json.loads(Path('forecast-transient.json').read_text())
    with Path('relaxation.csv').open('w') as fp:
        writer=None
        for c in study['cases']:
            for law in (primary,rival):
                assert relaxation.profile(c,law)==transient_forecast[c['label']][law]
            dat,model_error,eq_error=relaxation.scores(c,primary,rival)
            ok=ok and model_error<1e-9 and eq_error<1e-6
            transient.append((c['label'],dat[-1]['half_response_sweeps'],dat[-1]['rival_half_sweeps'],model_error,eq_error))
            if writer is None:
                writer=csv.DictWriter(fp,list(dat[0]));writer.writeheader()
            for row in dat:writer.writerow({k:number(v) if isinstance(v,float) else v for k,v in row.items()})
regression=lever_regression()
ok=ok and abs(regression[0])<1e-12 and abs(regression[1]-1)<1e-12
summary=dict(id=study['id'],title=study['title'],finding=finding,level=study['level'],status='passed' if ok else 'failed')
dump('summary.json',summary)
text=[f"# {study['id']} · {study['title']}",'',finding,'',
      f"Registered checks **{summary['status']}**. Largest primary absolute error {worst:.6g} {q}. Largest held-out competitor separation {sep:.6g} {q}. The declared separation criterion was {ep:g} {q}"+(' or larger (strict >).' if ep else ' (numerical agreement to 1e-9).'),'',
      '| Preparation | Reading | Forecast | Competitor | Funded / issued | Missed / issued | Exhausted returns / issued |','|---|---:|---:|---:|---:|---:|---:|']
for a in scores:text.append('| '+a['case']+' | '+' | '.join(f"{a[k]:.7g}" for k in ('measured','candidate','competitor','funded','missed','exhausted'))+' |')
for port in ('phase','rod'):
    w=max((w for w in witnesses if w['port']==port),key=lambda w:w['radius'])
    text.append(f"\nOn {w['case']}, the reduced funded reader with initial mask {w['initial']}, {w['jumps']} jumps and bit {w['bit']} admits {port} values {w['lower']:.7g} and {w['upper']:.7g}. The largest irreducible individual midpoint error on these preparations is {w['radius']:.7g}. [Path witnesses](counter-witnesses.csv) give the swap words and issued weights.")
text+=['',f"The four-hop all-contact regression returned {regression[0]:.7g} impulse units and {regression[1]:.7g} in-phase contrast, against the registered values 0 and 1."]
text+=['',study['interpretation'],'',study['level']+'. '+study['supplied'],'',
       'The raw table includes every positive-probability path. Funded conditional clock and length means, their per-issued signals, heat, work, entropy and reverse-path checks are in [scores.csv](scores.csv). A missed or exhausted read contributes zero issued signal. Hidden outcomes stored for audit are unavailable to the recorder. See [protocol](protocol.md) and [frozen forecast](forecast.json).']
if transient:
    text+=['','## Approach to equilibrium in a held field','',
           'For each case the first integer sweep within half the initial difference from Gibbs equilibrium is measured on the direct right-site reader. One sweep comprises three externally ordered bond exposures. No time-per-sweep calibration is supplied. [Transient populations](relaxation.csv)','',
           '|Case|Observed half-response sweeps|Rival half-response sweeps|Max candidate error|Final Gibbs discrepancy|','|---|---:|---:|---:|---:|']
    text += [f'|{name}|{t}|{u}|{me:.4g}|{ee:.4g}|' for name,t,u,me,ee in transient]
Path('result.md').write_text('\n'.join(text)+'\n')
