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
def eff(x):
    g=x[:14].reshape(2,7)
    c=x[14:50].reshape(6,6)
    rows=[]
    for t in (1,2,3):
        E=lambda x,i: np.where(np.min(x[:,i-1:i+2],axis=1)>0,np.arccosh((x[:,i-1]+x[:,i+1])/(2*x[:,i])),np.nan)
        a=E(g,t)
        b=E(c,t-1) if t>1 else np.full(6,np.nan)
        ratio=lambda y:np.sqrt(y[1:]**2-y[0]**2)/a
        rows.extend([*a,*b,*ratio(b[:3]),*ratio(b[3:]),*np.log(g[:,t]/g[:,t+1]),*np.log(c[:,t-1]/c[:,t])])
    return np.array(rows)
def free(W,L,T=12,m=.1):
    A=np.zeros((T,L,L,3*W-2))
    _,G=invert(A,W,m)
    c=matter(A,G)
    # Independent momentum-space Green function, with open x
    delta=np.eye(W-1,k=1)
    u=[]
    for y,z in [(0,0),(1,0),(1,1)]:
        p=2*np.pi*np.array([y,z])/L
        R=0
        for k in np.pi*(2*np.arange(T)+1)/T:
            r=np.r_[p,k]
            D=(4+m-np.cos(r).sum())*np.eye(4)+1j*sum(np.sin(q)*g for q,g in zip(r,gamma[1:]))
            H=np.kron(np.eye(W-1),D)-np.kron(delta+delta.T,np.eye(4))/2+np.kron(delta-delta.T,gamma[0])/2
            R+=np.exp(1j*np.arange(1,7)*k)*np.trace(gamma[3]@np.linalg.inv(H)[:4,:4])/T
        u.extend(R)
    assert np.max(abs(c-np.array(u)))<1e-12
    E=2*np.arcsinh(np.sqrt([1,2])*np.sin(np.pi/L))
    e=np.exp(-E[:,None]*np.arange(T+1))
    return np.r_[(e+e[:,::-1])[:,:7].ravel(),c,c]
def fmt(row):
    return ' '.join('%.6f'%x for x in row)
def read(base,W,L,h,m):
    tag=str(W)+str(L)+str(h)+str(m)
    return [np.loadtxt(base/(tag+'.obs')),np.loadtxt(base/(tag+'.fields')) if m==1 else None]
def stat(base,W,L,m):
    data=[read(base,W,L,h,m) for h in range(2)]
    for h,(obs,X) in enumerate(data):
        a=obs[:,2]
        print('stream',h,'accept P defect moves h(y,z,t) maxWind lag1P',fmt([obs[:,1].mean(),a.mean(),obs[:,3].mean(),obs[-1,4],*obs[:,5::2].mean(0),*abs(obs[:,6::2]).max(0),np.corrcoef(a[:-1],a[1:])[0,1]]))
    obs=np.vstack([d[0] for d in data])
    ph=obs[:,[2,3,5,7,9]]
    for name,y in zip(['prior','err'],jk(ph,np.ones(len(ph)),lambda v:v,48)):print(name,fmt(y))
    if m!=1:return
    X=np.vstack([d[1] for d in data])
    assert X.shape==(256,53) and (X[:,1]==np.tile(np.arange(128),2)).all()
    w=np.exp(X[:,2]-max(X[:,2]))
    w/=sum(w)
    print('ESS maxW firstFraction',fmt([1/(w@w),w.max(),w[:128].sum()]))
    for name,y in zip(['sea','err'],jk(ph[::3],w,lambda v:v)):print(name,fmt(y))
    x=X[:,3:]
    for name,y in zip(['record','err'],jk(x,w,lambda v:v)):print(name,fmt(y))
    print('t    Eg(ax,diag) EcL(0,ax,diag) EcR(0,ax,diag) R_L(ax,diag) R_R(ax,diag) logratios(g,cL,cR)')
    for name,r in [('free',eff(free(W,L))),('probe',eff(x.mean(0))),('cold',eff(w[:128]@x[:128]/w[:128].sum())),('hot',eff(w[128:]@x[128:]/w[128:].sum())),('full',eff(w@x)),('err',jk(x,w,eff)[1]),('err32',jk(x,w,eff,32)[1])]:
        for i,row in enumerate(r.reshape(3,-1)):print(name,i+1,fmt(row))
def static(base,W,L):
    P=[];X=[]
    for h in range(2):
        tag=str(W)+str(L)+str(h)+'1'
        A=np.fromfile(base/(tag+'.bin')).reshape(128,12,L,L,3*W-2)
        P.extend(np.exp(1j*A[...,3].sum(axis=1)))
        X.extend(np.loadtxt(base/(tag+'.fields'))[:,2])
    w=np.exp(X-max(X))
    P=np.array(P)
    C=np.fft.ifft2(abs(np.fft.fft2(P))**2).real/(L*L)
    data=np.column_stack([P.real.mean((1,2)),C.reshape(len(P),-1)])
    def f(x):
        Y=np.log(x[1:].reshape(L,L)/x[0]**2)/12
        D=np.fft.fft2(Y).real
        return np.array([x[0],Y[0,0],(Y[0,1]+Y[1,0])/2,(Y[0,2]+Y[2,0])/2,D[0,0],(D[1,0]+D[0,1])/2,D[1,1]/2+D[1,-1]/2])
    for name,y in zip(['static','err'],jk(data,w,f)):print(name,fmt(y))
    d=4*np.sin(np.pi/L)**2*np.arange(3)
    i=np.arange(1,W)[:,None]
    print('Dirichlet beta G',fmt((2/W*np.sin(np.pi*i/W)**2/(d+4*np.sin(np.pi*i/(2*W))**2)).sum(0)))
if __name__=='__main__':
    for j,base in enumerate(map(Path,sys.argv[1:])):
        for m in ([4,1] if j==0 else [1]):
            for W,L in [(2,4),(3,4),(2,6)]:
                print('CASE',j,W,L,m)
                stat(base,W,L,m)
                if m==1:static(base,W,L)
