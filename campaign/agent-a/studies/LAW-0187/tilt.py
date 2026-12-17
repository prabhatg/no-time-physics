import numpy as np,sys
from pathlib import Path
# Complete cosine transform on L=4, symmetrize antipodal tie. Average over axes x,y.
def tilted(q,k):
    return ((q[:,0]+2*q[:,1]+q[:,3])+2*np.cosh(k)*(q[:,0]-q[:,3])
            +np.cosh(2*k)*(q[:,0]-2*q[:,1]+q[:,3]))*.25
for f in sorted(Path(sys.argv[1]).glob('b*/4-*.corr')):
    T=int(f.stem.split('-')[1])
    a=np.loadtxt(f)[:,3:].reshape(-1,5,T//2+1,8)
    for k in [0,.25,.5,1]:
        P=tilted(a[...,0],2*k)
        D=tilted(a[...,3],k)
        assert np.all(P>0)
        r=D**2/(64*P)
        assert r.max()<=1+1e-7
        print(f.parent.name,f.stem,'tilt',k,'max individual %.7f'%r.max(),
              'mean ratio by lag',np.round(D.mean(0)**2/(64*P.mean(0)),6))
