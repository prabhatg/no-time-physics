"""Conditioned center loops, vacuum overlap and homogeneous field."""
import numpy as np
from scipy.linalg import solve_triangular
from scipy.special import hyp1f1
from history import ck,log
def solve(C,c):
    return solve_triangular(np.eye(len(C))-c*C,C,lower=False,unit_diagonal=True,check_finite=False)
def transport(u,v,z):
    # A ray based at vertex i is crossed at start height, strictly above its base.
    r=(v[None,:]<v[:,None])*z[None,:]
    p=np.cumsum(r,axis=1)-r
    return p-p.diagonal()[:,None]
def kernel(U,G,c):
    H=solve(U,c)
    d=H-U*G
    return -2*c*(d-d.conj().T)
def loss(Z):
    if not len(Z):return 0.
    return np.linalg.slogdet(np.eye(len(Z))+Z.conj().T@Z)[1]
def trial(t,x,s,rho,b,test=False):
    u=(t+x)*b;v=(t-x)/b
    p=u.argsort();u,v,z=u[p],v[p],s[p]
    C=np.triu(v[:,None]<v[None,:],1).astype(float)
    c=-.5/rho;G=solve(C,c)
    U=C*np.exp((2j*np.pi/3)*transport(u,v,z))
    Z=kernel(U,G,c)
    if test:
        d=np.exp(1j*np.arange(len(z)))
        R=d[:,None]*d.conj()[None,:]
        ck(kernel(R*U,G,c),R*Z)
        ck(loss(Z),loss(R*Z))
        ck(np.linalg.det(np.eye(len(C))-c*U),1.)
        ck(kernel(C,G,c),np.zeros_like(C)) if len(C) else None
        T=solve(U,c);J=T-T.conj().T
        log('B bare and marked loss',rho,b,loss(G-G.T),loss(J))
    # Analytic derivative of the normalized, flat-subtracted chain at F=0.
    phase=-v[:,None]*(u[None,:]-u[:,None])/2
    L=np.eye(len(G))+c*G
    d=L@(C*phase)@L-G*phase
    slope=-2*c*(d+d.T)
    sigma=.15*rho
    A=kernel(C*np.exp(1j*sigma*phase),G,c)
    if test:
        ck(kernel(C*np.exp(1j*1e-5*phase),G,c)/(1j*1e-5),slope,1e-6)
    record=[len(t),3*loss(Z),loss(A),np.sum(slope**2)]
    for R in [1,2,4,7,8]:
        for T in [.25,.5,1]:
            mask=(t<T)&(x<R)
            record.extend([mask.sum(),1. if s[mask].sum()%3==0 else -.5])
    return np.array(record)
def sample():
    rng=np.random.default_rng(31503)
    for rho in [2,4,8]:
        for b in [1,4,16]:
            for j in range(512):
                n=rng.poisson(8*rho)
                t,x=rng.uniform(size=(2,n));x*=8
                s=rng.choice([-1,0,1],n,p=[.05,.9,.05])
                y=trial(t,x,s,rho,b,j==0)
                if j<8:ck(y,trial(t,x,s,rho,b*16))
                log('run',rho,b,j,*y)
def route():
    rng=np.random.default_rng(31504)
    x=[]
    for j in range(4096):
        n=rng.poisson(16)
        u=np.arange(n+2)
        v=np.r_[-1,rng.permutation(n),n]
        z=np.r_[0,rng.choice([-1,0,1],n,p=[.05,.9,.05]),0]
        U=np.triu(v[:,None]<v[None,:],1)*np.exp(2j*np.pi/3*transport(u,v,z))
        G=solve(U,-1/16)[0,-1]
        up=G*np.exp(-2j*np.pi/3*z.sum())
        x.append([G.real,up.real,(G-up).real])
        if j%128==127:
            block=np.array(x[-128:])
            log('route block',j,*block.sum(0),*(block**2).sum(0))
    a=hyp1f1(1/2.4,1,-2.4);d=np.exp(-2.4)*hyp1f1(-.85/2.4,1,2.4)
    for v,q in zip(np.array(x).T,[a,d,a-d]):
        e=v.std(ddof=1)/64
        log('route mean SE theory',v.mean(),e,q)
        assert abs(v.mean()-q)<6*e
if __name__=='__main__':sample();route()
