"""Two signed central hops, exactly two writable hops; no intervening movement."""
import csv,json,sys
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
import engine
pre=sys.argv[1]=='freeze'
cases=json.loads(Path('closure/cases.json').read_text())
def evaluate(c,metric,rival=False):
    engine.P['metric']=metric
    if pre:return engine.forecast(c,rival)
    return engine.instrument(c)
rows=[]
for c in cases:
    for metric in ['Ax','By','ptr','span']:
        x,p,d,e=evaluate(c,metric)
        y=evaluate(c,metric,True)[0] if pre else None
        rows.append((c['name'],metric,x,y,p,d,e))
path=Path('closure/forecast.csv' if pre else 'closure/readings.csv')
with path.open('w',newline='') as f:
    w=csv.writer(f);w.writerow(('case','metric','candidate' if pre else 'observed','rival','returned','missed','exhausted'));w.writerows(rows)
if not pre:
    with open('closure/forecast.csv') as f:fore=list(csv.DictReader(f))
    result=['# Exactly two signed central hops','',
            'The readout budget gives a complete return only when the first physical hop is across the central bond and the next hop reverses it. A path with any other hop is retained in the exhausted or missed class. The recorded excitations are indistinguishable. The observed event pair fixes the signed displacements of the degenerate pointer.','',
            '| Preparation | Readout | Per-issued observation | Rival minus observation | Returned fraction | Conditional reading |','|---|---|---:|---:|---:|---:|']
    for ((name,metric,x,_,p,miss,ex),fr) in zip(rows,fore):
        assert abs(p+miss+ex-1)<1e-9 and abs(float(fr['candidate'])-x)<1e-8
        conditional=f'{x/p:.9g}' if p else 'undefined (no return)'
        result.append(f'| {name} | {metric} | {x:.9g} | {float(fr["rival"])-x:+.9g} | {p:.9g} | {conditional} |')
    result.extend(['','The outer-pair control has initial middle occupations 00 or 11. Its first hop cannot be the required forward center exchange. All conditional readings on this case are undefined. The post-score wording replaces the original NaN rendering for zero return. Per-issued scores and settings are unchanged.','','The pointer-only part of the conditional phase disturbance reverses because opposite rotations act on the same qubit. The barrier still filters clock amplitudes; associated dephasing and single-clock evolution can persist. Only erased-pointer and transparent-pointer clock readings are predicted to coincide. A new independent mark at each hop retains which-clock information.'])
    Path('closure/result.md').write_text('\n'.join(result)+'\n')
