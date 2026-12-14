from pathlib import Path
import sys,json
import numpy as np
from exact import product,p
from local_predict import construct,indices
from predict import lattice
root=Path(sys.argv[1])
r=np.load(root/'new-ref.npz')
a=np.load(root/'new.npz')
rows=[]
limits=dict(x=.002,q=.002,c=.002,k=.008)
for tag in sorted(set(k.split('_')[0] for k in r.files)):
    def f(k):return a[tag+'_'+k]
    def b(k):return r[tag+'_'+k]
    x,y,h=map(int,tag)
    X,Y,groups,coords=indices(x,y)
    A,S,m,n=product(b('A'),x,y,64)
    L,R=construct(A[np.ix_(X,Y)],groups,p)
    eye=np.eye(len(Y),dtype=np.int64)
    assert not ((L@R-eye)%p).any() and not ((R@L-eye)%p).any()
    F=(32*(S-S.T))%p
    assert not ((F[np.ix_(X,Y)]@L.T-A[np.ix_(X,Y)])%p).any()
    span=int(np.max(np.abs(coords[:,None]-coords[None,:])*(L!=0)))
    _,S0,G,*_=lattice(x,y,h,64)
    F0=32*(S0-S0.T)
    full=np.eye(len(A))
    full[np.ix_(Y,Y)]=f('L')
    residual=max(np.linalg.norm(M,2) for M in [full@F0@full.T-b('A'),
        f('L')@f('R')-eye,f('R')@f('L')-eye,G@full-G])
    peaks=[float(max(abs(fun(k+str(t))[sl]).max() for t in range(4)))
        for fun in [b,f] for k,sl in [('q',slice(None)),('x',slice(m,m+n))]]
    err=[]
    for i in range(4):
        errs={}
        for k in limits:
            diff=f(k+str(i))-b(k+str(i))
            errs[k]=float(np.linalg.norm(diff,2) if diff.ndim==2 else abs(diff).max())
        errs['gauss']=float(abs(b('D')@f('x'+str(i))[:m]-f('q'+str(i))).max())
        err.append(errs)
    ok=all(e[k]<=limit for e in err for k,limit in limits.items())
    ok=ok and span<=3 and residual<1e-10 and f('forbidden')<1e-20 and min(peaks)>.01
    rows.append(dict(tag=tag,err=err,peaks=peaks,span=span,residual=float(residual),
                  cost=float(f('cost')),forbidden=float(f('forbidden')),passed=bool(ok)))
    print(tag,rows[-1]['passed'],span,residual,f('cost'),f('forbidden'))
for k in [*limits,'gauss']:
    print(k,max(e[k] for row in rows for e in row['err']))
print('peak floor',min(min(t['peaks']) for t in rows))
(root/'local-scores.json').write_text(json.dumps(rows,indent=2)+'\n')
