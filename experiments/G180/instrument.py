"""Gauge-invariant SU(2) plaquette truncated in the character basis."""
import numpy as np
from scipy.linalg import expm
CASES=[(n,"j4") for n in (3,5,8,10)]
READINGS=("vacuum_flux","fundamental_flux","higher_flux")
def families(case): return ("uniform","mixed")
def build(n,angle,case):
    size={"j4":9,"j6":13}[case]
    j=np.arange(size)/2
    electric=np.diag(4*j*(j+1))
    magnetic=np.eye(size,k=1)+np.eye(size,k=-1)
    init=np.zeros(size,complex)
    init[0]=1
    transfer={}
    for sign in (-1,1):
        h=.12*electric-(.29+.78*sign*angle)*magnetic
        transfer[sign]=expm(-1j*h)
    return init,{(i,s):m for i in range(n) for s,m in transfer.items()}
def decode(rho,n,case):
    p=np.diag(rho).real
    return dict(zip(READINGS,(p[0],p[1],sum(p[2:]))))
