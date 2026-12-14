"""Second implementation, explicit matrices in the conserved sector.
Basis is excitation location (controller,store) x bath x relative recoil."""
import numpy as np
from itertools import product
def devices():
    for i,(p,d) in enumerate([(1.,1.),(.77,.61),(.42,.83),(.04,.24)]):
        for k,(eta,nu) in enumerate([(0.,0.),(.045,.078),(.46,.63),(.83,.91),(.61,0.)]):
            for o in [-1,1]:
                yield [i,k,o,p,d,eta,nu,o*(.11+.13*i),o*(.24-.07*k),.31+.13*i]
def R(angle):
    return np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
def setup(z,sign):
    i,k,o,p,d,eta,nu,phi,theta,alpha=z
    I=np.eye(2)
    origin=np.eye(8,dtype=complex)[:,0]
    writer=np.kron(np.eye(4),R(alpha))@origin
    def move(charge,mark,angle):
        loan=np.kron(R(np.pi/2),np.eye(4))
        # Bath marking at the store only, then partial return.
        bath=np.block([[np.eye(4),np.zeros((4,4))],[np.zeros((4,4)),np.kron(R(mark),I)]])
        close=np.kron(np.diag([np.exp(1j*phi),1])@R(-np.arcsin(np.sqrt(charge))),np.eye(4))
        ctrl=np.block([[np.kron(I,R(theta)@R(angle)),np.zeros((4,4))],
                       [np.zeros((4,4)),np.eye(4)]])
        total=ctrl@close@bath@loan
        assert np.max(abs(total.conj().T@total-np.eye(8)))<1e-12
        return total@origin
    early=[np.kron(np.eye(4),R(j*np.pi/2))@origin for j in range(4)]
    late=[move(p,eta,j*np.pi/2) for j in range(4)]
    double=move(d,eta+sign*nu,alpha-theta)
    return writer,early,late,double
def experiments(z,sign):
    w,r,s,b=setup(z,sign)
    def detector(v,u):
        return [[float(np.linalg.norm(v+e*t*u)**2/2) for e in [1,-1]] for t in (1,-1j)]
    # A tag, opposite writer (1/4) and selected loss (1/4), B two matched pair paths.
    m=[detector(w/np.sqrt(32),v/np.sqrt(32)) for v in r]
    m+=[detector(v/np.sqrt(32),u/np.sqrt(32)) for v in r[:2] for u in s[:2]]
    m+=[detector(u/np.sqrt(20),b/np.sqrt(20)) for u in s]
    P=np.array(m)
    Q=np.array([np.vdot(v[:4],v[:4]).real for v in [s[0],b]])
    U=np.column_stack([(s[i]-s[i+2])/2 for i in (0,1)])
    assert np.max(abs(U.conj().T@U-Q[0]*np.eye(2)))<1e-11
    assert np.max(abs(U[4:]))<1e-11 and np.max(abs(w[4:]))<1e-11
    assert np.max(abs(P.sum(-1)-np.array([1/16]*8+[.1]*4)[:,None]))<1e-11
    return P,np.clip(Q,0,1)
def issue(z,sign,k,l):
    # Explicitly add paths only at coincident total ladder loss.
    w,r,s,b=setup(z,sign)
    u,v=2*k-1,2*l-1
    amp=np.array([1,u+v,u*v])/4
    weight=amp@amp
    row=[]
    for t in [1,1j,-1,-1j]:
        cells=[]
        for bit in [0,1]:
            y=np.zeros((5,8),complex)
            for j,a in enumerate(amp):
                y[j]+=a*(w if j==2 else r[0])/2
                # Other double paths enter only through their norms.
                y[j+2]+=a*(2*bit-1)*t*(b if j!=2 else np.kron(np.eye(4),R(z[-1]))@b)/2
            cells.append(np.linalg.norm(y)**2/weight)
        row.append(cells)
    return np.array(row)
