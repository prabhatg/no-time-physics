"""Post-score audit on all 80 issued readings, with a separate paired endpoint diagnostic."""
import csv,json,sys,hashlib
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
p=Path(sys.argv[1])
a=Path(sys.argv[2])
out=Path(sys.argv[3])
out.mkdir(parents=True,exist_ok=True)
read=lambda f:json.loads(f.read_text())
def csvrows(f):
    with f.open() as src:return list(csv.DictReader(src))
def write(name,items):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(items[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(items)
def show(x):return f'{float(x):.10f}'
design=read(p/'design.json')
X,Y=(design['gear'][s] for s in 'XY')
sub=design['sub']
W=design['window']+2*design['turn_guard']
assert (X,Y,sub,W)==(5,3,64,1040)
tol=F(str(design['tol_count']))
trip={int(row['trip']):row for row in csvrows(p/'issued/trips.csv')}
rr=csvrows(p/'reveal/reunion.csv')
end={(int(r['trip']),r['species']):r for r in rr}
assert len(rr)==len(end)==80 and set(end)=={(i,s) for i in range(40) for s in 'XY'}
assert all(row['returned']=='1' for row in rr)
# Only X and Y carried counts and the Y turn mark are passed to this estimator.
# Bound the amplitude of a persistent slowdown of Y after W return ticks.
def estimate(cx,cy,t):
    k=F(Y,X)
    baseline=k*cx
    D=baseline-cy
    E=baseline-t-W
    # Measured X,Y less their exact nominal counts lie between -1/sub and 1.
    # The unrounded turn mark lies between t and t+1.
    num=(D-k-F(1,sub),D+1+k/sub)
    den=(E-k-1,E+k/sub)
    assert den[0]>0
    quotient=[n/d for n in num for d in den]
    return min(quotient),max(quotient),D/E,E
rows=[]
for i in range(40):
    x,y=(end[i,s] for s in 'XY')
    lo,hi,est,exposure=estimate(F(x['carried']),F(y['carried']),int(trip[i]['turn_mark_Y']))
    assert hi>=0
    rows.append(dict(trip=i,split=trip[i]['split'],exposure=show(exposure),rate_loss=show(est),
                     lower=show(lo),upper=show(hi),zero_excluded=int(lo>0)))
    # A validation against revealed truth, only after estimation.
    truth=F(y['late'])
    assert lo<=truth<=hi
    rows[-1].update(revealed_late=y['late'])
write('paired.csv',rows)
print('Paired check: zero excluded on',sum(r['zero_excluded'] for r in rows),'of 40 trips.')
for rate in ['0.0','0.005']:
    subrows=[r for r in rows if r['revealed_late']==rate]
    print('Revealed',rate,'n',len(subrows),'positive',sum(r['zero_excluded'] for r in subrows),
          'estimates',min(float(r['rate_loss']) for r in subrows),max(float(r['rate_loss']) for r in subrows),
          'intersection',max(float(r['lower']) for r in subrows),min(float(r['upper']) for r in subrows))
# Independent per-record comparison, no imports from the apparatus or scorer.
alt=read(a/'alt-count.json')
primary={r['trip']:r for r in read(a/'count.json')['trips']}
energy=read(a/'energy.json')['ledger_forecast']
calls=read(a/'calls.json')
assert len(alt)==80 and len(primary)==40 and 'NO-TRIPS' not in calls.values()
h=read(p/'reveal/hidden.json')
assert h['carrier']=='direct' and h['lam']==1.3 and h['law']=='hyp' and h['m0']==12
assert h['store']==h['pause']==0 and h['eta']==h['g']=={'X':1,'Y':1} and h['g_split']==.99
expected=dict(law='HYPERBOLIC',inertia='FULL/FULL',turn='CONTINUOUS',work_closure='CLOSED',mutual_predicted='AGREE')
for route in ['grouped','split']:
    for s in 'XY':
        expected[f'bridge_{route}_{s}']='FAILS'
        expected[f'reciprocity_{route}_{s}']='RECIPROCAL' if route=='grouped' else 'NOT-RECIPROCAL'
assert calls==expected
print('All',len(calls),'categorical calls match this revealed family member.')
print('No missing returns, no count no-calls, no pauses. HOLDS and UNRESOLVED eligible: 0 and 0.')
checks=[]
for (i,s),r in sorted(end.items()):
    assert r['returned']=='1' and F(r['pause'])==0
    late=s=='Y' and F(r['late'])>0
    true=F(r['carried'])/F(r['home'])
    err=F(str(alt[f'{i}-{s}']['forecast']))/true-1
    ep=F(str(primary[i][s]['forecast']))/true-1
    assert (abs(err)<=tol)==(abs(ep)<=tol)
    lo,hi=map(lambda x:F(str(x)),energy[trip[i]['n_out']+','+trip[i]['n_back']])
    checks.append(dict(trip=i,species=s,route='split' if int(trip[i]['split']) else 'grouped',late=int(late),
               ratio=show(true),primary_error=show(ep),alternate_error=show(err),in_band=int(abs(err)<=tol),
               in_energy_band_if_forced=int(lo*(1-tol)<=true<=hi*(1+tol))))
write('per-reading.csv',checks)
print('Counts by species, late flag, in tolerance')
for k,n in sorted(Counter((r['species'],r['late'],r['in_band']) for r in checks).items()):print(*k,n)
print('Energy band matches if forced outside eligibility',sum(r['in_energy_band_if_forced'] for r in checks),'of 80')
print('Largest accepted absolute alternate error',max(abs(float(r['alternate_error'])) for r in checks if r['in_band']))
print('Late Y relative error range',min(float(r['alternate_error']) for r in checks if r['late']),max(float(r['alternate_error']) for r in checks if r['late']))
assert hashlib.sha256((p/"score.json").read_bytes()).hexdigest()=="d9bf15b2cb373cecf5a37bbf7a6389c19e67ea9f533b59a31f0d7778b64312a1"
print('B published score SHA-256',hashlib.sha256((p/'score.json').read_bytes()).hexdigest())
