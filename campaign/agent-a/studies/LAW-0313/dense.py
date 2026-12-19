"""Importance sampler, 2x2 cells with 9 actual fixed-length site fields."""
import numpy as np
from scipy.stats import vonmises_fisher
r=np.random.default_rng(313664)
N=4096
def unit(x):return x/np.linalg.norm(x,axis=1)[:,None]
def child(x):
    # Real orthogonal Householder reflection maps e1 to the supplied parent.
    a=vonmises_fisher(np.eye(6)[0],4).rvs(size=N,random_state=r)
    w=x.copy();w[:,0]-=1
    w=unit(w)
    return a-2*w*(w*a).sum(1)[:,None]
def trial(K):
    # Axial gauge, vertical links and bottom horizontals identity.
    i=np.arange(1-K,2)
    j=r.integers(3,size=(N,2,K+1,1))
    s=r.choice([-1,0,1],size=(N,2,K+1,1),p=[.05,.9,.05])
    H=(1-3*(np.arange(3)==j))*s
    flux=np.stack([H[:,:,x:x+K].sum(2) for x in (0,1)],axis=2)
    U=np.exp(2j*np.pi*flux.cumsum(1)/(3*K))
    assert abs(np.prod(U,axis=3)-1).max()<1e-11
    v=np.empty((3,3,N,6))
    v[0,0]=unit(r.standard_normal((N,6)))
    for x in range(3):
        if x:v[0,x]=child(v[0,x-1])
        for y in [1,2]:v[y,x]=child(v[y-1,x])
    z=v[1:,:,:,:3]+1j*v[1:,:,:,3:]
    C=(z[:,:-1].conj()*z[:,1:]).transpose(2,0,1,3)
    terms=np.exp(4*(C*U).sum(3).real)
    W=terms.prod((1,2))
    result=[]
    for R,T in [(1,1),(1,2),(2,1),(2,2)]:
        g=U[:,T-1,:R].prod(1)
        a=g.sum(1)
        u=a.real/3;h=(abs(a)**2-1)/8;y=(a*a-a.conj()).real/6
        if K==1:assert max(abs(h-1).max(),abs(y-u).max())<1e-11
        result.extend([u,h,y])
    return W,np.array(result).T,terms[:,0,0]
def log(*xs):print(*(format(x,'.11g') if isinstance(x,(float,np.floating)) else x for x in xs))
for K in (1,16):
    dataset=[]
    for j in range(64):
        w,z,u=trial(K)
        line=[w.sum(),w@w,w.max(),u.sum(),u@z[:,0],*(w@z)]
        log('block',K,j,*line)
        dataset.append(line)
    b=np.array(dataset);tot=b.sum(0)
    mean=tot[5:]/tot[0]
    def se(num,den,mu):
        return (num-den*mu).std(axis=0,ddof=1)/np.sqrt(64)/den.mean()
    err=se(b[:,5:],b[:,[0]],mean)
    log('K ESS max-weight',K,tot[0]**2/tot[1],b[:,2].max()/tot[0])
    for i,(R,T) in enumerate([(1,1),(1,2),(2,1),(2,2)]):
        x,h,y=mean[3*i:3*i+3];a,c,d=err[3*i:3*i+3]
        log('means then SE',K,R,T,x,h,y,a,c,d)
        if K==1:assert x+6*a>=.85**(R*T)
        else:assert h+6*c>=.25 and y+6*d>=(x-6*a)/2
    mu=tot[4]/tot[3];sig=se(b[:,4],b[:,3],mu)
    log('one-cell',K,mu,sig)
    if K==1:
        from pathlib import Path
        ref=float(next(x for x in Path('vortex.log').read_text().splitlines() if x.startswith('K R T N P bare3 bare8 bare6 charged3 charged8 charged6 1 1 1 ')).split('[')[4].split()[0])
        assert abs(mu-ref)<6*sig
