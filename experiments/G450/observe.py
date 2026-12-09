"""Hidden apparatus, with complex amplitudes, explicit measurement operators and terminal Born readout."""
import numpy as np
from scipy.linalg import expm
import math

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
PAULI={'X':X,'Y':Y,'Z':Z}

def apparatus(kind,case,source,cal,refined=False):
    x,y,z=source
    rho=np.array([[(1+z)/2,(x-1j*y)/2],[(x+1j*y)/2,(1-z)/2]],complex)
    if np.linalg.eigvalsh(rho).min() < -1e-12: raise ValueError('Nonphysical preparation')
    # Bench supply known to the hidden evaluator. Forecast uses the one-contact count standard.
    def contact(g):
        axis,area=g
        H=PAULI[axis] * area*(0.37 if axis!='Z' else 0.53)
        if refined:
            w,v=np.linalg.eigh(H)
            return (v*np.exp(-1j*w))@v.conj().T
        return expm(-1j*H)
    if kind in ('ramsey','order','fullramsey'):
        rho=np.kron(np.ones((2,2))/2,rho)
        for g in case['contacts']:
            u=contact(g)
            gate=np.block([[I,0*I],[0*I,u]])
            rho=gate@rho@gate.conj().T
        return np.trace(np.kron(Y,I)@rho).real.item()
    for j,g in enumerate(case['contacts'],1):
        u=contact(g);rho=u@rho@u.conj().T
        if kind=='tag' and j==case['tag_after']:
            eta=case['tag_strength'];rw=np.zeros((2,2),complex)
            for sign in (-1,1):
                m=np.diag(np.sqrt((1+sign*eta*np.array([1,-1]))/2))
                rw+=m@rho@m.conj().T
            rho=rw
    return rho[0,0].real.item()
