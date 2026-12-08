from common import ROOT, load_cases, write_rows
import numpy as np
from scipy.linalg import eigh_tridiagonal

def spectrum(n,a,b):
    return eigh_tridiagonal(np.zeros(n),np.resize([a,b],n-1))

def T60(M,r):
    e,V=spectrum(2*M+1,r,1.)
    mode=np.argmin(abs(e))
    return V[0,mode]**2,dict(energy=e[mode],other_sublattice=np.linalg.norm(V[1::2,mode])**2)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=T60(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
