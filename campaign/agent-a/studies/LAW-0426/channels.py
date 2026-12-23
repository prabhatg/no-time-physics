"""Independent matrix checks of the proposed extremizers and controls."""
import numpy as np
from numpy import pi, sqrt, sin, cos
from scipy.linalg import expm,block_diag

thr={'phase':pi/4,'record':pi*sqrt(3)/4,'return':pi*sqrt(7)/4}

def bound(kind,s):
    if s>=thr[kind]:return 1.
    if kind=='phase':return (1+sin(2*s))/2
    if kind=='record':return sin(np.hypot(s,pi/4))**2
    return sin(pi/4+pi-sqrt(pi*pi-s*s))**2

def build(kind,S):
    """Receiver ordering P0,P1,Q00,Q01,Q10,Q11. Sender controls a fixed Hamiltonian."""
    if kind=='phase':
        Y=np.array([[0,-1j],[1j,0]])
        return block_diag(Y,-Y),np.array([1.,0.]),1
    w=(pi/4 if kind=='record' else sqrt(pi*pi-S*S))/S
    pieces=[]
    for x in [0,1]:
        H=np.zeros((6,6),complex)
        for tag,j in enumerate([1,-1]):
            # local Q energies exist in both blocks independent of the choice.
            for b in (0,1):
                l=2+2*b+tag
                H[l,l]=-2*j*(-1)**b*w
            l=2+2*x+tag
            H[:2,l]=np.array([1,-1j*j])/sqrt(2)
            H[l,:2]=H[:2,l].conj()
        pieces.append(H)
    return block_diag(*pieces),np.array([1,1,0,0,0,0],complex)/sqrt(2),2

def check(kind,S):
    H,ini,d=build(kind,S)
    n=ini.size
    P=np.kron(np.eye(2),np.diag([1.]*d+[0.]*(n-d)))
    Q=np.eye(2*n)-P
    assert np.allclose(H,H.conj().T) and np.allclose(P@H@P,0)
    assert abs(np.linalg.norm(Q@H@P,2)-1)<1e-12
    U=expm(-1j*S*H)
    assert np.max(abs(U.conj().T@U-np.eye(2*n)))<2e-11
    psi=[np.kron(z,ini) for z in np.eye(2)]
    def reduced(u):
        y=u.reshape(2,n)
        return y.T@y.conj()
    rho=[reduced(U@z) for z in psi]
    for z in psi:
        assert abs(np.vdot(U@z,H@(U@z))-np.vdot(z,H@z))<1e-10
    occ=np.mean([np.trace(r[d:,d:]).real for r in rho])
    t=rho[0]-rho[1]
    if kind!='phase':t=block_diag(t[:d,:d],t[d:,d:])
    # Eigenvalue-derived optimal binary success, not a selected path probability.
    win=.5+abs(np.linalg.eigvalsh(t)).sum()/4
    assert abs(bound(kind,S)-win)<1e-10
    if kind=='return':assert occ<1e-20
    if kind=='record':
        assert abs(occ-(sin(np.hypot(S,pi/4))*S/np.hypot(S,pi/4))**2)<1e-11
    return win,occ

def endpoint_control():
    # No intermediate readout, or full P/Q dephasing at half time.
    # The first experiment is a unitary pulse. The second is a different channel.
    s=thr['return']
    H,ini,d=build('return',s)
    U=expm(-1j*H*s/2)
    n=ini.size
    P=np.kron(np.eye(2),np.diag([1.]*d+[0.]*(n-d)))
    Q=np.eye(2*n)-P
    r=[]
    for z in np.eye(2):
        w=U@np.kron(z,ini)
        assert abs(np.linalg.norm(Q@w)**2-7/16)<1e-11
        R=np.outer(w,w.conj())
        final=U@(P@R@P+Q@R@Q)@U.conj().T
        r.append(final.reshape(2,n,2,n).trace(axis1=0,axis2=2))
    t=r[0]-r[1]
    print('return_midpoint_dephase final_Q block_readout_success %.10f %.10f'%(
       np.trace(r[0][d:,d:]).real,.5+abs(np.linalg.eigvalsh(block_diag(t[:d,:d],t[d:,d:]))).sum()/4))

if __name__=='__main__':
    for kind,t in thr.items():
        print(kind,'threshold %.10f'%t)
        for f in [.1,.25,.5,.75,1.]:
            a,b=check(kind,t*f)
            print('fraction success endpoint_Q %.2f %.10f %.10f'%(f,a,b))
    endpoint_control()
    for s in [.1,.25,.5,1.]:
        print('budget and three optima %.3f %.10f %.10f %.10f'%(s,*(bound(k,s) for k in thr)))
