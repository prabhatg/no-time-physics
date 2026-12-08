from common import ROOT, load_cases, write_rows
import numpy as np
from scipy.linalg import eigh_tridiagonal

def spectrum(n,a,b):
    return eigh_tridiagonal(np.zeros(n),np.resize([a,b],n-1))

def T61(M,r):
    e,V=spectrum(2*M,r,1.)
    return e[M]-e[M-1],dict(lower=e[M-1],upper=e[M],left_pair_weight=np.sum(V[0,M-1:M+1]**2))

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=T61(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
