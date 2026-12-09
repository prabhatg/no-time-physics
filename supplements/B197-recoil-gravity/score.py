import csv,json,math
from pathlib import Path
def read(f):
    with open(f) as h:return list(csv.DictReader(h))
cases=json.loads(Path('inputs/cases.json').read_text());rows=read('readings.csv');pred={(r['case'],r['channel']):r for r in read('forecasts.csv')}
records=[];scores=[]
for c in cases:
    status='missed_return' if c['link']<2 else 'exhausted_record' if c['capacity']<1 else 'returned'
    records.append(dict(case=c['name'],status=status))
    assert any(r['case']==c['name'] for r in rows)==(status=='returned')
for r in rows:
    f=pred[r['case'],r['channel']]
    e=float(f['candidate'])-float(r['observed']);re=float(f['rival'])-float(r['observed'])
    assert abs(e)<2e-7 and abs(float(r['refinement']))<2e-7
    if r['channel']=='closure':assert abs(float(r['observed']))<1e-10
    scores.append({**f,**r,'candidate_error':e,'rival_error':re})
for dest,rs in [('issue-ledger.csv',records),('scores.csv',scores)]:
    with open(dest,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rs[0]);w.writeheader();w.writerows(rs)
values={(r['case'],r['channel']):float(r['observed']) for r in scores}
direct='reference-route';swap='swapped-route'
labels=[('total_debit','Total transferred mass'),('centroid','Energy-weighted source time'),('donor','Donor mass'),('in_flight','In-flight mass'),('receiver','Receiver mass'),('echo_excess','Excess outer-clock echo interval'),('span_excess','Excess surveyed span'),('clock_ratio_change','Inner/reference clock-ratio change'),('local_sine_change','Local transition sine-quadrature change')]
lines=['# Recoil records transferred to two gravity instruments and a material survey','',
       'Case 2 of G564 supplied 306 red and 1,232 blue recorded positives in separately read equal-issue panels. A fixed actuator gain converts these counts into pulse energies. The two routes below debit the same donor mass and have the same source time centroid. G564 does not supply a physical waveform. All downstream numbers are new synthetic predictions and independent calculations within the registered spherical Vaidya apparatus.','',
       '| Observable | Red to broad profile | Blue to broad profile | Difference (blue broad − red broad) |','|---|---:|---:|---:|']
for k,title in labels:
    l,r=[values[c,k] for c in (direct,swap)]
    lines.append(f'| {title} | {l:.10g} | {r:.10g} | {r-l:+.9g} |')
maxerr=max(abs(r['candidate_error']) for r in scores);grid=max(abs(float(r['refinement'])) for r in scores)
closure=max(abs(float(r['observed'])) for r in scores if r['channel']=='closure')
lines+=['',f'Seven of nine bridge issues returned ten channels each. One missed telemetry and one exhausted the register. The largest absolute difference from independently integrated readings was {maxerr:.5g} in native units, the largest refinement change was {grid:.5g}, and the maximum mass-ledger closure error was {closure:.5g}. No independence across the gravitational readings is claimed. The archive-specific synthetic detector strata provide no empirical uncertainty.',
        '', 'A source clock and total energy, even with a matched time centroid, do not specify the intermediate geometry in this model. At a fixed intermediate slice, the two routes return different enclosed masses, null-probe intervals and separately surveyed spans. The gain, router, pulse templates, time coordinate, operational survey slicing and gravitational laws are supplied. A measured match of both routing profiles at the same intermediate mass and surveyed span despite independently verified distinct fluxes would challenge the modeled actuation or gravity transfer. A next test would measure the drive waveform with a third calorimeter before using it to predict these clock and span differences.',
        '', '[Frozen protocol](protocol.md) · [Signed scores](scores.csv) · [Issue ledger](issue-ledger.csv) · [Inputs and upstream archive fingerprints](inputs/provenance.json)']
Path('result.md').write_text('\n'.join(lines)+'\n')
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="245"><title>Active gravitational mass budget by routing</title><rect width="720" height="245" fill="white"/><g stroke="none" font-family="sans-serif" font-size="14" fill="#1e3045"><text x="16" y="26">Gravitating mass on the common t = v − r survey cut</text>']
for i,c in enumerate((direct,swap)):
    x=165.;y=68+i*63;parts.append(f'<text x="12" y="{y+19}">{c}</text>')
    for k,col in zip(('donor','in_flight','receiver'),('#285f8c','#efad4a','#70a79a')):
        w=800*values[c,k];parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="30" fill="{col}"/>');x+=w
parts.append('<text x="16" y="208">Blue: donor. Gold: in flight. Green: receiver. Full stack = 0.54 geometric mass unit.</text></g></svg>')
Path('figure.svg').write_text('\n'.join(parts)+'\n')
