"""Independent checks from the published tables. No model imports."""
import csv
import numpy as np

def read(name):
    with open(name+'.csv') as fp:
        return [{k: v if k in ('model','case') else float(v) for k,v in r.items()}
                for r in csv.DictReader(fp)]

a,f,t=map(read,('assembly','force','transport'))
assert len(a)==len(f)==143 and sum(r['n'] for r in f)==5826
assert max(r['weight_error'] for r in a)<1e-7 and max(r['max_GR'] for r in f)<1e-7
assert a[2]['alternative_error']>.001
assert len(t)==12 and max(r['ledger_error'] for r in t)<1e-9
assert max(r['radar_error'] for r in t)<1e-7
fails=[(r['q'],r['T']) for r in t if max(r['dec_a'],r['dec_b'])>1]
assert fails==[(.45,6)]
for r in t:
    if r['q']==.45:
        assert r['late_C']-r['initial_C']>.04 and r['late_I']>r['initial_I'] and r['after']<r['before']
    if r['q']==0:
        assert abs(r['late_C']-r['initial_C'])<1e-10
for r in read('limits'):
    assert r['new_duration']<24 and max(r['dec_a'],r['dec_b'])<=1
for r in read('scalar'):
    if r['q']==.45:
        assert abs(r['late']-r['gr'])>.001 and r['radiation']>0
for r in read('coherence'):
    z=np.array([r['real'+str(i)]+1j*r['imag'+str(i)] for i in range(16)]).reshape(4,4)
    assert np.allclose(z,z.T.conj(),atol=1e-12,rtol=0) and abs(z.trace()-1)<1e-12
    assert np.linalg.eigvalsh(z).min()>-1e-11
    pt=z.reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4)
    assert abs((np.linalg.svd(pt,compute_uv=False).sum()-1)/2-r['negativity'])<1e-11
    if r['model']=='coherent':
        assert abs(r['mixed']/r['leading']-1)<.03 and r['negativity']>.49
    elif not r['model'].startswith('thermal'):
        assert r['negativity']<1e-10
d=read('detector')
assert min(r['reference'] for r in d if r['q']==.45)-max(r['reference'] for r in d if r['q']==0)>.01
for r in read('positive'):
    assert r['minimum']>=0 and max(abs(r['dS']),abs(r['dExtra']))<.001
g=read('gravity')
assert max(r['residual'] for r in g)<1e-4 and max(r['refine'] for r in g)<.001
assert max(r['slip'] for r in g if r['f']==.5)>.001
pairs={(r['f'],r['units'],r['k']):r['cold'] for r in g if r['fluid']}
contrast=max(abs(r['cold']-pairs[r['f'],r['units'],r['k']]) for r in g if not r['fluid'])
assert contrast>.01
print('Original stress violations retained:',fails)
print('Maximum constraint, refinement, tracer contrast:',max(r['residual'] for r in g),max(r['refine'] for r in g),contrast)
print('Numerical table checks passed')
