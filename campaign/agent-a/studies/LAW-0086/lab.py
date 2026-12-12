"""Calibration laboratory. No free detector or clock targets."""
import numpy as np
from math import sin,cos
from cmath import exp
MODES=('stable','fourth','pump','weak','mixed','offset','fresh','scalar')
RATES=[1/16,1.,1/16,1/4,1/4,1/32,1/32,1/8,1/16,1/16]+[1/10]*4

def rot(n,j,k,a):
    U=np.eye(n)
    U[j,j]=U[k,k]=cos(a)
    U[j,k],U[k,j]=-sin(a),sin(a)
    return U

def prepare(i,m):
    eta,xi,nu,beta=.49+.061*i,.63+.047*i,.77+.059*i,(-1)**i*(.26+.093*i)
    r,a,b,h=np.eye(4)
    n=cos(xi)*(cos(.21)*a+sin(.21)*b)+sin(xi)*h
    w=cos(eta)*r-sin(eta)*n
    s=cos(eta)*r+sin(eta)*n if m!='fresh' else cos(eta)*r+sin(eta)*(-sin(.21)*a+cos(.21)*b)
    d=exp(1j*beta)*(cos(nu)*r+sin(nu)*n)
    phi={'fourth':np.pi,'pump':np.pi,'weak':.0009}.get(m,0.)
    H=np.diag([1,1,1,exp(1j*phi)])
    tag=int(m=='pump')
    J=np.kron(H,np.eye(2)) if not tag else np.diag([1.]*7+[exp(1j*phi)])
    def active(v): return np.kron(v,np.eye(2)[tag])
    def quiet(v): return np.kron(v,[1.,0.])
    # Remote excitation labels. A two-state rotation followed by conditional loading.
    impurity=.12 if m=='mixed' else 2**-24
    delta=.09 if m=='offset' else 0
    ref=cos(nu+delta)*r+sin(nu+delta)*n
    if tag: ref=H@ref
    amps=rot(2,0,1,np.arcsin(np.sqrt(impurity)))[:,0]
    pair=np.stack([amps[0]*quiet(ref),amps[1]*quiet(r)],axis=1)
    old=np.stack([np.sqrt(p)*quiet(x) for p,x in zip([.5,.3,.2],[r,a,b])],axis=1)
    return active(w),active(r),J@active(s),J@active(d),J,pair,old

def split(L):
    return rot(3,1,2,np.arctan2(1,np.sqrt(L)))@rot(3,0,1,np.arccos(1/np.sqrt(2+L)))

def antisym(A,B,include_pump):
    # Two independently prepared columns with unobserved remote indices.
    ab=np.einsum('ia,jb->iajb',A,B).reshape(4,2,-1,4,2,B.shape[1])
    swapped=ab.transpose((3,4,2,0,1,5) if include_pump else (3,1,2,0,4,5))
    return np.linalg.norm(ab-swapped)**2/4

def settings(i,m,L):
    w,r,s,d,J,pair,old=prepare(i,m)
    U=split(L)
    x=U[:,0]
    V=np.eye(24,dtype=complex)
    V[16:,16:]=J.conj().T
    V=np.kron(U.T,np.eye(8))@V
    def reverse(A):
        out=V@np.kron(x[:,None],A)
        return np.linalg.norm(out[8:])**2
    T=np.concatenate((x[0]*w,-x[1]*r,x[2]*s))
    out=np.sum(abs((V@T).reshape(3,8))**2,axis=1)
    unit=np.stack((x[0]*w,x[1]*r,x[2]*s),axis=1)
    D=d[:,None]
    probs=[reverse(old),reverse(pair),antisym(D,pair,False),antisym(D,pair,True),
           reverse(D),reverse(unit),antisym(pair,pair,True)]
    quad=[np.linalg.norm(y+z*d)**2/4 for y in (r,s) for z in (1,-1j)]
    return np.linalg.norm(w+r)**2/4,x*x,out,np.array(probs+quad)

def observe(i,m,power):
    N=2**power
    def rng(j):return np.random.default_rng([8601,power,i,j])
    pilot=rng(0).binomial(N,settings(i,m,1)[0])
    L=4*pilot/N-2
    assert L>0
    _,p,test,probs=settings(i,m,L)
    def cat(j,v):return rng(j).multinomial(N,v/sum(v)).tolist()
    return dict(pilot=pilot,h=cat(1,p),test=cat(2,test),
                hits=[rng(j+3).binomial(N,v) for j,v in enumerate(probs)],
                lost=rng(20).negative_binomial(N,RATES).tolist())
