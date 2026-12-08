"""An electronic doublet and a tunnel-coupled dimer see a controlled polarity inversion."""
import numpy as np
from scipy.linalg import expm
ID="T125"
CASES=[(n,c) for n in (4,7,11) for c in ("free","staggered")]
NAMES=("electronic","dimer","exchange")
def worlds():return ("standard",)
def build(n,theta,case,world="standard",cut=0):
    x=np.array([[0,1],[1,0.]])
    z=np.diag([1.,-1.])
    v=np.kron([1,1],[1,1]).astype(complex)/2
    ops=[]
    for i in range(n):
        parity=(-1)**i if case=="staggered" else 1
        gates={}
        for sign in (-1,1):
            a=expm(-.5j*(.19+sign*parity*theta)*z)
            b=expm(-.5j*(.54*x+(.35+sign*parity*1.32*theta)*z))
            gates[sign]=np.kron(a,b)
        ops.append(gates)
    return v,ops
def decode(rho,n,case):
    c=np.array([[0,2.],[0,0.]])
    obs=(np.kron(c,np.eye(2)),np.kron(np.eye(2),c),np.kron(c,c.T))
    return {k:complex(np.trace(rho@o)) for k,o in zip(NAMES,obs)}
