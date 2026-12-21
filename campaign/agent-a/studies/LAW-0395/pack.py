"""Rebuild sufficient statistics from Pantheon+ raw STAT+SYS. No SNe dropped in projection."""
import numpy as np,hashlib,sys
from pathlib import Path
from scipy.linalg import solve_triangular
from scipy.interpolate import BarycentricInterpolator
# First-kind nodes in log(1+z). Interpolate only smooth log10(chi/z).
def knots(n):
    return .6*(1+np.cos(np.pi*(np.arange(n)+.5)/n))
def components(which,n,full=None):
    if which=='old':
        z,y,_=np.loadtxt('sky-old.dat').T; zh=z
        C=np.loadtxt('sky-oldcov.dat')
        W=np.eye(len(z))
    else:
        z,zh,y,idx,w=np.loadtxt('sky-plus.dat').T
        W=np.zeros((60,len(z))); W[idx.astype(int),np.arange(len(z))]=w
        C=np.loadtxt('sky-pluscov.dat')
        if full is not None:
            assert np.max(abs(W@full@W.T-C))<1e-12
            W=np.eye(len(z));C=full
    k=np.arange(n)
    B=BarycentricInterpolator(knots(n),np.eye(n),wi=(-1.)**k*np.sin(np.pi*(k+.5)/n))(np.log1p(z))
    L=np.linalg.cholesky(C)
    R=solve_triangular(L,W@np.column_stack((y-5*np.log10(z*(1+zh)),B,np.ones(len(y)))),lower=True)
    d=R[:,-1];R=R[:,:-1]-np.outer(d,d@R[:,:-1])/(d@d)
    return R.T@R
def source(path):
    raw=Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc'
    a=np.loadtxt('sky-selected.dat',dtype=int)
    return np.loadtxt(path,skiprows=1).reshape(1701,1701)[a][:,a]
if __name__=='__main__':
    C=source(sys.argv[1])
    for n in [20,32]:
        M=components('full',n,C)
        path=Path(f'full{n}.dat')
        if path.exists():
            assert np.allclose(M,np.loadtxt(path),atol=2e-8,rtol=2e-12)
        else:np.savetxt(path,M,fmt='%.16g')
        print(n,len(C),'verified')
