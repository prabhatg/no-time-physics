"""Floating point spectral search and calibration. No acceptance by this code."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from itertools import product
from functools import lru_cache
def basis(q,sea):
    return [t for t in product(range(-1,2),repeat=4)
            if sum(t)==q and (sea or min(t)>=0)]
@lru_cache(None)
def matrix(a,b,sea,k):
    states=list(product(basis(a,sea),basis(b,sea),product((-1,1),repeat=4)))
    ids=dict(zip(states,range(len(states))))
    d=[];c=[];r=[];I=[];J=[];V=[]
    for i,s in enumerate(states):
        x,y,z=s
        f=[p*p+t*t for p,t in zip(x,y)]
        d.append(sum(f));c.append(-sum(p*t for p,t in zip(f,z)))
        r.append(-sum(p*t for p,t in zip(z,z[1:]+z[:1]))/8)
        def move(j,t,v):
            u=(s[:j]+(tuple(t),)+s[j+1:])
            if u in ids:
                I.append(i);J.append(ids[u]);V.append(v)
        for j in range(4):
            t=list(z);t[j]*=-1;move(2,t,-1)
            for l in range(2):
                for sign in (-1,1):
                    t=list(s[l]);t[j]+=sign;t[j-1]-=sign
                    move(l,t,-.625)
    H=sp.csr_matrix((V,(I,J)),shape=(len(d),len(d)))+sp.diags(r)
    T=H.copy();T.data[:]=-(T.data==-.625).astype(float)
    v=np.ones(len(states))
    if k:
        I=[];J=[];V=[];seen=set();u=0
        for i,s in enumerate(states):
            if i in seen:continue
            parts={}
            for f in (s,tuple(t[::-1] for t in s)):
                parts[ids[f]]=1
            for j in list(parts):
                m=ids[tuple(t[2:]+t[:2] for t in states[j])]
                seen.update([j,m])
                if m in parts:break
                parts[m]=-1
            else:
                for j,w in parts.items():
                    I.append(j);J.append(u);V.append(w/len(parts)**.5)
                u+=1
        Q=sp.csr_matrix((V,(I,J)),shape=(len(states),u))
        H=Q.T@H@Q;T=Q.T@T@Q
        d=np.asarray(Q.power(2).T@np.array(d))
        c=np.asarray(Q.power(2).T@np.array(c))
        v=np.random.default_rng(198).normal(size=u)
    return H,np.asarray(d),np.asarray(c),v,T
def energy(a,b,sea,k,h,delta,t=.625):
    H,d,c,v,T=matrix(a,b,sea,k)
    H=H+(t-.625)*T
    M=H+sp.diags(d*delta+h*c)
    return eigsh(M,k=1,v0=v,which='SA',tol=1e-12)[0][0]
if __name__=='__main__':
    print('sea,h2,t,D,V,C,E,V1,C1,E1')
    for sea,h in product((0,1),(0,.5,1)):
        def mass(d):
            return energy(1,0,sea,0,h,d)-energy(0,0,sea,0,h,d)
        l=10**7;r=6*l
        assert mass(l/1e7)<1<mass(r/1e7)
        while r-l>1:
            m=(l+r)//2
            if mass(m/1e7)<1:l=m
            else:r=m
        print(sea,int(2*h),6250000,r,*(round(1e7*energy(a,b,sea,k,h,r/1e7))
              for k in (0,1) for a,b in ((0,0),(1,0),(1,1))),sep=',')

        if h==1:
            from scipy.optimize import root
            def conditions(z):
                v=energy(0,0,sea,0,h,*z)
                return [energy(1,0,sea,k,h,*z)-v-(1+4*k)**.5 for k in (0,1)]
            fit=root(conditions,(r/1e7,.625))
            assert fit.success
            m,t=[round(x*1e7) for x in fit.x]
            print(sea,2,t,m,*(round(1e7*energy(a,b,sea,k,h,m/1e7,t/1e7))
                  for k in (0,1) for a,b in ((0,0),(1,0),(1,1))),sep=',')
