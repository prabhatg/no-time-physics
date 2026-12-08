from common import ROOT, load_cases, write_rows
import numpy as np
from scipy.linalg import eigh_tridiagonal

def spectrum(n,a,b):
    return eigh_tridiagonal(np.zeros(n),np.resize([a,b],n-1))

def G123(L,a,b,offset):
    def read(n):
        e,V=spectrum(n,a,b)
        return (V[0]**2)@(e**(2*L+offset))
    short,long=read(L),read(L+1)
    return long-short,dict(short=short,long=long)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=G123(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
