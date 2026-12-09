import csv,json
from xml.sax.saxutils import escape
from pathlib import Path
from acquire import reading
d=Path(__file__).resolve().parent
spec=json.loads((d/'inputs.json').read_text()); cached=json.loads((d/'forecast.json').read_text());limit=spec['tolerance']
raw=[]; rows=[]
for c,f in zip(spec['cases'],cached,strict=True):
    read=[reading(c,h) for h in spec['half_baselines']]
    coarse,fine=read
    assert abs(c['pilot']-fine['forward'])<limit
    for key in ('forward','antipode','acceleration'):
        if fine[key] is not None: assert abs(coarse[key]-fine[key])<limit,(c['name'],key)
    raw.append({'case':c['name'],'sampling':read})
    r={'case':c['name'],'role':c['role'],'forward':fine['forward'],'antipode':fine['antipode'],'acceleration':fine['acceleration']}
    for rule in ['monopole','local_drive']:
        for i,key in enumerate(['antipode','acceleration']):
            r[rule+'_'+key+'_forecast']=f[rule][i]
            r[rule+'_'+key+'_pass']=None if fine[key] is None else abs(fine[key]-f[rule][i])<=limit
    r['combined_antipode_forecast']=f['combined_antipode']
    r['combined_antipode_pass']=None if fine['antipode'] is None else abs(fine['antipode']-f['combined_antipode'])<=limit
    rows.append(r)
(d/'readings.json').write_text(json.dumps(raw,indent=2)+'\n')
with (d/'scores.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 300"><rect width="800" height="300" fill="white"/><g font-family="sans-serif" fill="#193649"><text x="16" y="27">Antipodal fractional spectral drift in Hubble units</text><text x="16" y="50" font-size="13">Observed (black), cosmic only (blue), local drive only (red)</text>']
for j,r in enumerate(rows):
    y=78+j*34; svg.append(f'<text x="18" y="{y}">{escape(r["case"])}</text>')
    if r['antipode'] is None:continue
    svg.append(f'<path stroke="#ccc" d="M315 {y}H770"/>')
    for key,off,color in [('monopole_antipode_forecast',-5,'#4d91c2'),('local_drive_antipode_forecast',5,'#c65740'),('antipode',0,'#162c35')]:
        svg.append(f'<circle cx="{530+720*r[key]:.5f}" cy="{y+off}" r="4" fill="{color}"/>')
svg.append('<text x="308" y="290">−0.3</text><text x="526" y="290">0</text><text x="740" y="290">+0.3</text></g></svg>')
(d/'figure.svg').write_text('\n'.join(svg)+'\n')
headline='The cosmic and accelerated twins matched forward drift {:.8f}. Their opposite beams returned {:+.8f} and {:+.8f}. The mixed twin returned {:+.8f} with independently read acceleration {:+.8f}.'.format(rows[1]['forward'],rows[1]['antipode'],rows[2]['antipode'],rows[3]['antipode'],rows[3]['acceleration'])
report=['# Matched forward spectra and opposite-beam readings','',headline,'','| Configuration | Forward drift | Antipodal drift | Local acceleration |','|---|---:|---:|---:|']
for r in rows:
    show=lambda v: 'missing' if v is None else f'{v:+.8f}'
    report.append('| '+' | '.join([r['case']]+[show(r[k]) for k in ('forward','antipode','acceleration')])+' |')
report+=['','The mixed rule used the common forward pilot and separately calibrated local drive. It met the frozen tolerance on all four returned held-out opposite-beam readings. The two pure rules both failed for the mixed twin. With both additional readers missing, a single forward spectrum left the alternatives unresolved. All conditional numerical forecasts, both baseline lengths and raw local displacements are archived. These simulations presume FLRW transport and stable comoving sources.']
(d.parent/'extension.md').write_text('\n'.join(report)+'\n')
base=d.parent/'summary.json'
s=json.loads(base.read_text());s['finding']+=' '+headline;s['directional_extension']={'heldouts':4,'missing':1,'combined_success':int(sum(r['combined_antipode_pass'] for r in rows if r['role']=='holdout'))}
assert s['directional_extension']['combined_success']==4
base.write_text(json.dumps(s,indent=2)+'\n')
with (d.parent/'result.md').open('a') as f:f.write('\n## Observer acceleration and antipodal spectra\n\n'+headline+' [Directional extension and missed geometry](extension.md)\n')
