"""Nested Poisson diamonds, no spectral projection or endpoint deletion."""
import numpy as np
import sympy as s
from pathlib import Path

def sample(gen,T):
    n=gen.poisson(np.pi*T**4/24)
    depth=T/2*gen.random(n)**.25
    t=np.sort((T/2-depth)*gen.choice([-1,1],n))
    x=gen.normal(size=(n,3))
    x*=((T/2-np.abs(t))*gen.random(n)**(1/3)/np.linalg.norm(x,axis=1))[:,None]
    return np.column_stack((t,x))

def links(P):
    t=P[:,0]
    delta=t[None,:]-t[:,None]
    R=delta>np.linalg.norm(P[:,None,1:]-P[None,:,1:],axis=2)
    L=R&~((R.astype(float)@R)>0)
    D=L.T.astype(float)-L
    hits=[]
    for i in np.flatnonzero((t<0)&(P[:,1]>t)):
        after=np.flatnonzero(R[i]&(t<0))
        if len(after)==1 and P[after[0],1]<t[after[0]]:
            j=after[0]
            assert D[i,j]==-1
            hits.append((int(i),int(j)))
    return D,hits

def candidates(P,i,sign):
    d=sign*(P[:,0]-P[i,0])
    use=np.flatnonzero((d<=1)&(d>np.linalg.norm(P[:,1:]-P[i,1:],axis=1)))
    assert len(np.unique(d[use]))==len(use)
    use=use[np.argsort(d[use])]
    out=[]
    for k,j in enumerate(use):
        earlier=use[:k]
        if not any(d[j]-d[earlier]>np.linalg.norm(P[earlier,1:]-P[j,1:],axis=1)):
            out.append(j)
    return out

def row(P,i,j):
    u=candidates(P,i,1)
    v=candidates(P,j,-1)
    if j not in u:
        assert i not in v and P[j,0]-P[i,0]>1
        return [0,0]
    return [1+u.index(j),1+v.index(i)]

gen=np.random.default_rng(172376)
shell=np.random.default_rng(173377)
large=np.random.default_rng(173378)
for _ in range(24):sample(gen,4)
out=[]
for i in range(24):
    P=sample(gen,6)
    _,h=links(P)
    for T,T0 in [(6,0),(7,6),(8,7),(10,8),(12,10)]:
        if T0:
            X=sample(shell if T<=8 else large,T)
            P=np.vstack((P,X[(abs(X[:,0])+np.linalg.norm(X[:,1:],axis=1))>T0/2]))
        if T==10:r10=[]
        for a,b in h:
            r=row(P,a,b)
            out.append([i,T,len(P),a,b,*r])
            if T==10:r10.append(r)
            if T==12:assert r10.pop(0)==r
np.savetxt('ranks.dat',out,fmt='%d',header='run T N base tip outgoing_rank incoming_rank')
A=np.array(out)
for k in [1,2,3]:
    z=np.log((k+.5)/(k-.5))
    S=np.log(k+.5)+(k-.5)*z
    print('K, gap, S, joint bound per pair',k,*['%.9g'%v for v in (z,S,1+np.log(k))])
    for T in [6,7,8,10,12]:
        R=A[A[:,1]==T]
        assert len(R)==56
        valid=(R[:,5]>0)&(R[:,5]<=k)&(R[:,6]<=k)
        print('T, kept, too long, lost to cap, windows with readings',T,sum(valid),sum(R[:,5]==0),sum((R[:,5]>0)&~valid),len(set(R[valid,0])))
for n in [2,8,32,128]:
    a=np.arange(n)
    T=(np.abs(a[:,None]-a[None,:]+n)<n+.5).astype(float)
    assert np.array_equal(T,np.triu(np.ones((n,n))))
    s=np.linalg.svd(T,compute_uv=False)
    expected=.5/np.sin(np.pi*(2*a+1)/(4*n+2))
    assert np.allclose(s,expected,rtol=1e-9,atol=0)
    print('n, trace bound per event',n,'%.10g'%(sum(s)/(2*n)))
