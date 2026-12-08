"""Vacuum mixing, decay and signed coherent forward scattering in a two-flavour model."""
import numpy as np
CASES=[(n,c) for n in (3,6,10) for c in ("medium","vacuum")]
READINGS=("initial_flavour","converted","decay")
def families(case): return ("uniform",)
def build(n,angle,case):
    mix=np.array([[1,1],[1,-1.]])/np.sqrt(2)
    vacuum=mix@np.diag(np.exp(-1j*np.array([-.26,.26])-.5*np.array([.34,.04])))@mix.T
    transfer={}
    for sign in (-1,1):
        dispersion=sign*angle*.86 if case=="medium" else 0.
        material=np.diag(np.exp(-.5j*dispersion*np.array([1.,-1.])))
        transfer[sign]=vacuum@material
    return np.array([1.,0.],complex),{(i,s):m for i in range(n) for s,m in transfer.items()}
def decode(rho,n,case):
    p=np.diag(rho).real
    return dict(zip(READINGS,(p[0],p[1],1-sum(p))))
