"""Longitudinal doublet clock and an anharmonic three-level clock."""
import numpy as np
from scipy.linalg import expm
CASES=[(n,"co-driven") for n in (3,5,8,11)]
READINGS=("doublet","three-level","exchange")
def families(case): return ("uniform",)
def build(n,angle,case):
    initial=np.kron([1.,1.],[1.,1.,0.]).astype(complex)/2
    drive=np.array([[.12,.32,0],[.32,-.68,.52],[0,.52,.35]])
    free=np.diag([0.,.37,1.13])
    transfer={}
    for sign in (-1,1):
        a=np.diag(np.exp(-1j*np.array([0.,.21+angle*sign])))
        b=expm(-1j*(free+angle*sign*drive))
        transfer[sign]=np.kron(a,b)
    return initial,{(i,s):m for i in range(n) for s,m in transfer.items()}
def decode(rho,n,case):
    a=np.array([[0,2],[0,0]],complex)
    b=np.zeros((3,3),complex)
    b[0,1]=2.
    operators=[np.kron(a,np.eye(3)),np.kron(np.eye(2),b),np.kron(a,b.conj().T)]
    return {name:complex(np.trace(rho@op)) for name,op in zip(READINGS,operators)}
