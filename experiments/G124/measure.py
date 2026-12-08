from common import ROOT, load_cases, write_rows
import numpy as np
from scipy.linalg import eigh_tridiagonal

def spectrum(n,a,b):
    return eigh_tridiagonal(np.zeros(n),np.resize([a,b],n-1))

def G124(M,r):
    e,V=spectrum(2*M+1,r,1.)
    intensity=V[:,np.argmin(abs(e))]**2
    ratio=intensity[-1]/intensity[0]
    return np.log(ratio)/(2*np.log(.75)),dict(ratio=ratio,neighbor_ratio=intensity[2]/intensity[0])

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=G124(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
