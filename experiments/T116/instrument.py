"""A finite pointer retains a phase-dependent record of a running doublet."""
import numpy as np
from scipy.linalg import expm
CASES=[(n,case) for n in (3,6,10) for case in ("zero-phase","pi-phase")]
READINGS=("mark_mass","marked_fringe","unconditional_fringe")
def families(case): return ("uniform",)
def build(n,angle,case):
    x=np.array([[0,1],[1,0.]])
    z=np.diag([1.,-1.])
    pointer=np.zeros((4,4),complex)
    for a,e in enumerate((.17,.78)):
        phase=-1 if a==1 and case=="pi-phase" else 1
        c,s=np.sqrt(1-e),phase*np.sqrt(e)
        pointer[2*a:2*a+2,2*a:2*a+2]=[[c,-s],[s,c]]
    transfer={}
    for sign in (-1,1):
        local=np.kron(expm(-.5j*(.71*x+sign*angle*z)),np.eye(2))
        for i in range(n):
            transfer[i,sign]=pointer@local if i==1 else local
    return np.array([1.,0.,1j,0.],complex)/np.sqrt(2),transfer
def decode(rho,n,case):
    coherence=np.array([[0,2],[0,0]],complex)
    mark=np.diag([0,1])
    m=np.trace(rho@np.kron(np.eye(2),mark)).real
    cm=np.trace(rho@np.kron(coherence,mark))/m
    cu=np.trace(rho@np.kron(coherence,np.eye(2)))
    return dict(zip(READINGS,(m,cm,cu)))
