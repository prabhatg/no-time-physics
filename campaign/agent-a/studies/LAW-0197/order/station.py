"""A prescribed single detector translation. Terminal links are boundary data."""
from flint import arb
import numpy as np
from fractions import Fraction as F

def shift(R,P,A,delta,da,D):
    maximal=~R.any(1)
    sites=np.flatnonzero(R.any(1)&~R[:,~maximal].any(1))
    candidates=[(int(P[p,p])-int(P[m,m]),int(p),int(m)) for p in sites for m in np.flatnonzero(R[p])]
    def entry(M,i,j,rad):
        return arb(int(M[i,j]))/D+arb(0,rad)
    # Try links with larger variance difference first.
    for _,p,m in sorted(candidates,key=lambda x:-abs(x[0])):
        x,y=entry(P,p,p,delta),entry(P,m,m,delta)
        if not (abs(x-y)>arb('1e-5') and abs(x*x-y*y)>arb('1e-7')):continue
        J=[int(i) for i in np.flatnonzero(R[p])]
        assert not R[J].any() and m in J
        t={i:4*entry(P,p,i,delta)*entry(A,p,i,da) for i in J}
        z=sum(t[i]*t[j]*entry(P,i,j,delta) for i in J for j in J)
        if abs(x*x-y*y+z)>arb('1e-7'):
            print('nonstationary terminal link',p,m)
            return
    raise AssertionError('No terminal violation resolved')

def control():
    # Exact weights of DFT basis vectors in a stationary eight-slot meter.
    # X_ij = sum c_k exp(2πik(i-j)/8). Equality by formal coefficients.
    W={1:F(3,2),-1:F(1,2)}
    C={}
    for i,x in W.items():
        for j,y in W.items():C[i+j]=C.get(i+j,0)+x*y
    assert C=={2:F(9,4),-2:F(1,4),0:F(3,2)}
    for row,k in [(W,1),(C,2)]:
        assert len({i%8 for i in row})==len(row)
        assert all(t>0 for t in row.values())
        u,v=row[k],row[-k]
        assert u==3**k*v and (u+v)/(u-v)==F(3**k+1,3**k-1)
    print('KMS ratios 1/3 and 1/9, static weight 3/2')
