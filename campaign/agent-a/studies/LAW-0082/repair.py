"""Derived after the primary misses. Never changes the primary scores."""
import numpy as np
from predict import gain
def invert(X,Y,H,A=None,B=None):
    N,M=len(X[1]),len(Y[1])
    total=0j
    maxgain=0
    for n in range(2,N):
        for m in range(M-2):
            w=gain(X,Y,2,n,m)
            # Sum over both final counts and both first branches.
            factor=8*np.sqrt(X[1][n]*X[1][n-1]*Y[1][m+1]*Y[1][m+2])*(1-X[1][n-2])*(2-Y[1][m+1]-Y[1][m+2])
            if factor<1e-12:
                if w:return None,None
                continue
            phase=1 if A is None else A[n]*B[m+2].conjugate()
            unit=sum(H[n-2,m+2-k-l,k,l] for k in (0,1) for l in (0,1))
            total+=w/factor*unit*phase
            maxgain+=4*w/factor
    return total,maxgain
if __name__=='__main__':
    import json
    from apparatus import calibrate
    rows=json.load(open('records.json'))
    with np.load('frequencies.npz') as src:
        for r,item in enumerate(rows):
            f,x,y,m=item['case']
            X,Y=[{g:calibrate(f,w,m,g) for g in (1,2)} for w in (x,y)]
            seq=src[f'r{r}_3']
            signs=[-1,1]
            roots=[1,-1j,-1,1j]
            H=np.einsum('i,j,ijabkl,k,l->abkl',roots,roots,seq,signs,signs)/4
            b,radius=invert(X,Y,H)
            print(r,None if b is None else abs(b-complex(*item['measured']['F2'])),radius)
