import sys,json
from pathlib import Path
import numpy as np
root=Path(sys.argv[1])
P=np.load(root/'forecast.npz')
R=np.load(root/'benchmark.npz')
assert np.all(P['cone']==0) and np.all(P['bad']!=0)
limits={'x':.002,'q':.002,'c':.002,'k':.008}
rows=[]
for den in (64,128):
    for case in sorted({k.split('_')[0] for k in R.files}):
        def p(key): return P[f'{case}_{den}_{key}']
        def ref(key): return R[f'{case}_{key}']
        m=p('D').shape[1]
        n=int(case[0])*int(case[1])
        assert all(np.array_equal(p(k),ref(k)) for k in ['A','D'])
        assert p('nullity')==p('D').shape[0]-1 and p('cosmin')>0
        assert p('residual')<1e-10
        assert p('witness')[2]!=0 and p('rival')<1e-20
        row=dict(case=case,den=den,witness=p('witness').tolist())
        row.update({k:p(k).item() for k in ['residual','nullity','gap','cosmin','defect',
                    'bracket','leak','fraction','local','rival']})
        row['errors']=[]
        for t in range(4):
            error={}
            for k in limits:
                diff=p(k+str(t))-ref(k+str(t))
                error[k]=float(np.max(abs(diff)) if diff.ndim==1 else np.linalg.norm(diff,2))
            error['gauss']=float(np.max(abs(p('D')@p('x'+str(t))[:m]-p('q'+str(t)))))
            assert error['gauss']<1e-10
            row['errors'].append(error)
        row['peaks']=[float(max(abs(f(k+str(t))[sl]).max() for t in range(4)))
                      for f in [p,ref] for k,sl in [('q',slice(None)),('x',slice(m,m+n))]]
        row['pass']=min(row['peaks'])>.01 and all(e[k]<=a for e in row['errors'] for k,a in limits.items())
        rows.append(row)
    subset=[r for r in rows if r['den']==den]
    print(den,'passed',sum(r['pass'] for r in subset),'min peak',min(min(r['peaks']) for r in subset))
    for k in list(limits)+['gauss']:
        print(k,max(e[k] for r in subset for e in r['errors']),
              'passing lags',sum(e[k]<=limits.get(k,1e-10) for r in subset for e in r['errors']))
    for k in ['defect','fraction','local','leak','bracket','rival','residual','gap','cosmin']:
        print(k,min(r[k] for r in subset),max(r[k] for r in subset))
print('wrong-sign charge and norm defects',P['bad'])
(root/'scores.json').write_text(json.dumps(dict(cases=rows,bad=P['bad'].tolist(),
                cone=P['cone'].tolist(),limits=limits),indent=2)+'\n')
