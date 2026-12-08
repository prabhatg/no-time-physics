"""Explicit two-position amplitudes, rail pair last. No Fourier sectors evolve this state."""
import numpy as np
from scipy.linalg import expm
from common import N

EYE=np.eye(4)
X=np.array([[0.,1.],[1.,0.]])
ANG={"blank":0.,"A":.1,"B":.2}
CONTACT_GEN=np.zeros((4,4))
CONTACT_GEN[1,2]=CONTACT_GEN[2,1]=1
PHI=np.arctan2(4,3)


def initial(centers):
    psi=np.zeros((N,N,4),complex)
    for da in range(-4,5):
        for db in range(-4,5):
            weight=(5-abs(da))*(5-abs(db))
            psi[centers[0]+da,centers[1]+db,1]=weight*np.exp(1j*np.pi*(da-db)/4)
    return psi/np.linalg.norm(psi)


def gates(a,b,enabled):
    unit=np.kron(expm(-1j*ANG[a]*X),expm(-1j*ANG[b]*X))
    contact=expm(-1j*PHI*CONTACT_GEN) if enabled else EYE
    pinned=np.kron(expm(-1j*PHI*X),np.eye(2)) if enabled else EYE
    return unit,contact,pinned


def step(psi,gs,model):
    free,contact,pinned=gs
    collision=psi@free.T
    if model=="mobile":
        ix=np.arange(N)
        collision[ix,ix,:]=collision[ix,ix,:]@contact.T
    else:
        collision[42,:,:]=collision[42,:,:]@pinned.T
    shifted=np.empty_like(psi)
    for pair,(da,db) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
        shifted[:,:,pair]=np.roll(collision[:,:,pair],(da,db),axis=(0,1))
    return shifted


def counters(psi,next_state,initial_K=None):
    # Unit-normalized joint FFT and regroup by modular pair sum.
    joint_k=(abs(np.fft.fft2(psi,axes=(0,1),norm="ortho"))**2).sum(axis=2)
    pA=joint_k.sum(axis=1)
    pB=joint_k.sum(axis=0)
    sectors=np.zeros(N)
    for a in range(N):
        sectors+=np.roll(joint_k[a],a)
    direction=(abs(psi)**2).sum(axis=(0,1))
    rr,rl,lr,ll=direction
    lA=lr+ll
    rB=rr+lr
    phase=np.sin(4*np.pi*np.arange(N)/N)
    moment=np.vdot(psi,next_state)
    # Purity of B for a global pure state is a supplementary measure, not a frozen score.
    joint=psi.reshape(N,N,2,2).transpose(0,2,1,3).reshape(2*N,2*N)
    reduced=joint.conj().T@joint
    purity=np.vdot(reduced,reduced).real
    info=dict(norm=sectors.sum(),p_RR=rr,p_RL=rl,p_LR=lr,p_LL=ll,
              A_left=lA,B_right=rB,H_A=float(phase@pA),H_B=float(phase@pB),
              covariance=lr-lA*rB,U_re=moment.real,U_im=moment.imag,
              K_TV_from_initial=0. if initial_K is None else .5*np.sum(abs(sectors-initial_K)),
              B_reduced_purity=purity)
    return info,np.column_stack((pA,pB,sectors))


def layer_counts(psi):
    p=(abs(psi)**2).sum(axis=2)
    return dict(coincidence=np.trace(p),spatial_mean_A=np.arange(N)@p.sum(axis=1),
                spatial_mean_B=np.arange(N)@p.sum(axis=0),
                boundary_mass=p[[0,-1],:].sum()+p[1:-1,[0,-1]].sum())
