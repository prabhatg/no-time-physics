"""Independent check by integrating the mobile polarization by parts in k_y."""
import numpy as np
from pathlib import Path
def test(n,m=.1):
    t,w=np.polynomial.legendre.leggauss(n)
    p=(t+1)*np.pi/2
    w=w/2
    sy,sz,st=np.ix_(*([np.sin(p)]*3))
    cy,cz,ct=np.ix_(*([np.cos(p)]*3))
    wt=w[:,None,None]*w[None,:,None]*w[None,None,:]
    value=0.
    for sx,cx,wx in zip(np.sin(p),np.cos(p),w):
        M=4+m-cx-cy-cz-ct
        Q=M*M+sx*sx+sy*sy+sz*sz+st*st
        a=sx*sy*(1-2*(M+cx)*(M+cy)/Q)
        value+=wx*np.sum(wt*(2-4*a*a)/Q**2)
    return value
rows=(Path(__file__).resolve().parents[1]/'hessian.log').read_text().splitlines()
beta_mobile=float(next(l.split()[5] for l in rows if l.startswith('0.1 36 ')))
for n in [24,36,48]:
    value=test(n)
    print('Wilson IBP',n,'%.12f'%value)
assert abs(value-beta_mobile)<1e-9
