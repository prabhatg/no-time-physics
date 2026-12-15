"""Pair the stars on each field before resampling. All times in lattice units."""
import numpy as np, sys
from pathlib import Path
from wilson import invert,matter,gamma
np.seterr(invalid='ignore',divide='ignore')
def jk(X,w,fun,n=16):
    # normalised expectation then nonlinear statistic
    m=X.shape[0]
    Z=(w[:,None]*X).reshape(m//n,n,-1).sum(1)
    B=w.reshape(m//n,n).sum(1)
    mu=fun(Z.sum(0)/B.sum())
    loo=np.array([fun((Z.sum(0)-z)/(B.sum()-b)) for z,b in zip(Z,B)])
    err=np.sqrt(((loo-loo.mean(0))**2).sum(0)*(len(B)-1)/len(B))
    return mu,err

def fmt(u):
    return ' '.join('%.6f'%v for v in u)

def energies(x,t):
    G=x[:21].reshape(3,7)
    C=x[21:69].reshape(8,6)
    P=x[69:76][None,:]
    def e(Y,i):
        valid=Y[:,i-1:i+2].min(1)>0
        return np.where(valid,np.arccosh((Y[:,i-1]+Y[:,i+1])/(2*Y[:,i])),np.nan)
    g=e(G,t)
    a,b=np.split(e(C,t-1),2)
    sec=np.sqrt(a[1:]**2-a[0]**2)
    null=2*np.arcsinh(np.r_[np.sin(np.pi/L)*np.sqrt([1,2]),np.sin(2*np.pi/L)])
    return np.r_[g,a,b,e(P,t),sec,sec/g,sec/null]

def free(W,L):
    A=np.zeros((12,L,L,3*W-2))
    _,G=invert(A,W)
    from wilson import neutral
    c=matter(A,G)
    delta=np.eye(W-1,k=1)
    direct=[]
    for y,z in [(0,0),(1,0),(1,1),(2,0)]:
        p=2*np.pi*np.array([y,z])/L
        u=0
        for k in np.pi*(2*np.arange(12)+1)/12:
            r=np.r_[p,k]
            D=(4.1-np.cos(r).sum())*np.eye(4)+1j*sum(np.sin(q)*g for q,g in zip(r,gamma[1:]))
            H=np.kron(np.eye(W-1),D)-np.kron(delta+delta.T,np.eye(4))/2+np.kron(delta-delta.T,gamma[0])/2
            j=4*(W//2-1)
            u+=np.exp(1j*np.arange(1,7)*k)*np.trace(gamma[3]@np.linalg.inv(H)[j:j+4,j:j+4])/12
        direct.extend(u)
    assert np.max(abs(c-np.array(direct)))<1e-11
    E=2*np.arcsinh(np.r_[np.sin(np.pi/L)*np.sqrt([1,2]),np.sin(2*np.pi/L)])
    e=np.exp(-E[:,None]*np.arange(13))
    return np.r_[(e+e[:,::-1])[:,:7].ravel(),c,c,neutral(A,G)]

def static(x):
    v=np.log(x[1:].reshape(L,L)/x[0]**2)/12
    def star(y,z):
        return np.mean([v[i*a,j*b] for i in [1,-1] for j in [1,-1] for a,b in [(y,z),(z,y)]])
    return np.r_[x[0],[star(i,0) for i in range(1,L//2+1)],[star(i,i) for i in range(1,L//2+1)]]

base=Path(sys.argv[1])
for W,L in [(2,4),(2,6),(2,8),(4,4)]:
    print('CASE W L',W,L)
    samples=[]
    for h in [0,1]:
        stem='%d%d%d'%(W,L,h)
        x=np.loadtxt(base/(stem+'.fields'))
        assert x.shape==(64,79) and (x[:,1]==np.arange(64)).all()
        a=np.fromfile(base/(stem+'.bin')).reshape(64,12,L,L,3*W-2)
        p=np.exp(1j*a[...,3*(W//2)].sum(axis=1))
        r=np.fft.ifft2(abs(np.fft.fft2(p))**2).real/L**2
        samples.append(np.column_stack([x[:,2:],p.real.mean((1,2)),r.reshape(64,L*L)]))
        obs=np.loadtxt(base/(stem+'.obs'))
        print('start',h,'accept P defect moves h(y,z,t) maxwind',fmt([*obs[:,1:4].mean(0),obs[-1,4],*obs[:,5::2].mean(0),*abs(obs[:,6::2]).max(0)]))
    X=np.vstack(samples)
    w=np.exp(X[:,0]-max(X[:,0]))
    w/=w.sum()
    print('ESS maxWeight coldFraction',fmt([1/(w@w),w.max(),w[:64].sum()]))
    x=X[:,1:]
    for lab,y in zip(['record','err8'],jk(x[:,:76],w,lambda u:u,8)):print(lab,fmt(y))
    print('static P axial 1:L/2 diagonal 1:L/2')
    for lab,y in zip(['potential','err8'],jk(x[:,76:],w,static,8)):print(lab,fmt(y))
    print('t field(10 11 20) L & R(00 10 11 20) neutral00 secant(10 11 20) R(10 11 20) R_freePhoton(10 11 20)')
    ref=free(W,L)
    for t in [2,3]:
        func=lambda u:energies(u,t)
        print('free',t,fmt(func(ref)))
        for h in [0,1]:
            a=slice(64*h,64*(h+1))
            print('start',h,t,fmt(func(w[a]@x[a]/w[a].sum())))
        print('both',t,fmt(func(w@x)))
        for bs in [8,16]:
            print('err',bs,t,fmt(jk(x,w,func,bs)[1]))
