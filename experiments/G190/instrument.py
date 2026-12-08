"""Two-flavour coherent matter evolution with a retaining near-detector pointer."""
import numpy as np
from scipy.linalg import expm
ID="G190"
CASES=[(n,c) for n in (4,7,11) for c in ("lower-energy","higher-energy")]
NAMES=("near_mark","far_conversion","joint_mark_conversion")
def worlds():return ("standard",)
def build(n,theta,case,world="standard",cut=0):
    dm=1.25 if case=="lower-energy" else .67
    x=np.array([[0.,1.],[1.,0.]])
    z=np.diag([1.,-1.])
    mark=np.zeros((4,4))
    for j,eff in enumerate((.71,.18)):
        c,s=np.sqrt(1-eff),np.sqrt(eff)
        mark[2*j:2*j+2,2*j:2*j+2]=[[c,-s],[s,c]]
    # Positive matter potential has a sign-modulated component around a fixed offset.
    hop={s:np.kron(expm(-.5j*(dm*np.sin(.92)*x+(.97+1.36*s*theta-dm*np.cos(.92))*z)),np.eye(2)) for s in (-1,1)}
    return np.array([1.,0.,0.,0.],complex),[{s:mark@u if i==2 else u for s,u in hop.items()} for i in range(n)]
def decode(rho,n,case):
    v=np.diag(rho).real
    return dict(zip(NAMES,(v[1]+v[3],v[2]+v[3],v[3])))
