"""Four-dimensional unitary within the resonant sector.
Input columns are 11 and 22 with flag zero. Output order 11/0,22/0,11/1,22/1."""
import numpy as np
from corrected import ports
def issue(case):
    a,b,c,h,L,sig,p,chi=case
    eye=np.eye(2,dtype=complex)
    X=eye[::-1]
    theta=np.arccos(c)
    def rotation(t):return np.cos(t)*eye+1j*np.sin(t)*X
    # Unitary on bath x flag, restricted after explicit flag preparation.
    H=np.kron(np.array([[1,1],[1,-1]])/np.sqrt(2),eye)
    zero=eye*0
    U=np.block([[rotation(sig*theta),zero],[zero,rotation(sig*(theta-np.pi/2))]])@H
    assert np.max(abs(U.conj().T@U-np.eye(4)))<1e-12
    angles=np.array([1,2])*2*np.pi/3
    A=np.diag(np.exp(1j*(a+angles)))
    C=np.diag(np.exp(1j*(b+angles)))
    D=np.diag(np.exp(1j*(a+angles))*np.exp(1j*(b-angles)))
    Q=np.kron(eye,A@C@D)@U
    pair=np.kron(eye,A@C)
    rho=np.zeros((4,4),complex)
    rho[:2,:2]=[[p,-1j*chi*np.sqrt(p*(1-p))],[1j*chi*np.sqrt(p*(1-p)),1-p]]
    out=Q@rho@Q.conj().T
    cells=out.diagonal().real
    def diff(u,v):
        def prob(t):
            path=(u+t*v)/2
            return np.trace(path@rho@path.conj().T).real
        return complex(prob(1)-prob(-1),prob(-1j)-prob(1j))
    # Actual finite pointer probabilities on each input eigenvector.
    eig,V=np.linalg.eigh(rho)
    x,y,f=sum(w*np.array(ports(pair@v,Q@v,L)) for w,v in zip(eig,V.T))
    upper=cells[1]+cells[3]
    assert abs(sum(cells)-1)<1e-12
    return dict(A=diff(np.eye(4),h*np.kron(eye,A)),C=diff(np.eye(4),h*np.kron(eye,C)),
       S=diff(np.eye(4),h*h*pair),B=diff(np.eye(4),h*h*Q),
       K=diff(pair,Q),realPort=x,imagPort=y,fidelity=f,
       J=upper-rho[1,1].real,upper=upper,flag=sum(cells[2:]),
       coincidence=cells[1],cells=cells.tolist(),divert=(1-h**4)*sum(cells)/2)
