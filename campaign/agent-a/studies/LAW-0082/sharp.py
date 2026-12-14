"""Two number eigenstates, neutral pointer, no imported dynamics."""
import numpy as np
from itertools import product
def scatter(z,site,g):
    v=np.moveaxis(z,site,0)
    w=v.copy()
    w[g:,...,0]=(v[g:,...,0]-v[:-g,...,1])/np.sqrt(2)
    w[:-g,...,1]=(v[g:,...,0]+v[:-g,...,1])/np.sqrt(2)
    return np.moveaxis(w,0,site)
def launch(state,g,tag,source):
    start=np.stack([state,np.zeros_like(state)],axis=-1)
    mid=scatter(start,source,g)
    mid[...,1]*=tag
    out=scatter(mid,1-source,g)
    E=np.indices((9,9)).sum(0)[:,:,None,None]+np.array([0,g])
    for v in (mid,out):
        assert abs(np.sum((abs(v)**2-abs(start)**2)*E))<1e-10
        assert abs(np.linalg.norm(v)-np.linalg.norm(start))<1e-10
    return out
def probe(state,g,s,rev=1):
    return np.array([np.sum(abs(launch(state,g,r*rev,s))**2,axis=2) for r in (1,1j,-1,-1j)])
def pair(state,s):
    y=np.zeros((4,4,2,2))
    for i,r in enumerate((1,1j,-1,-1j)):
        z=launch(state,1,r,s)
        for k in (0,1):y[i,:,k,:]=probe(z[...,k],1,s).sum((1,2))
    return y
def runs():
    for (n,m),s in product([(4,2),(5,3),(6,4)],(0,1)):
        v=np.zeros((9,9,9),complex)
        v[(n,m,0) if s==0 else (m,n,0)]=1
        first=launch(v,1,1,s)
        for k,l in product((0,1),repeat=2):
            w=launch(first[...,k],1,1,s)[...,l]
            p=np.linalg.norm(w)**2
            E=np.indices((9,9)).sum(0)
            assert abs(np.sum(abs(w[:,:,0])**2*(E+k+l))-p*(n+m))<1e-10
            for mode in ('reuse','parity','copy','reset'):
                x=w/np.sqrt(p)
                if mode in ('parity','copy'):
                    y=np.moveaxis(x,s,0)
                    for j in range(9):y[j]=np.roll(y[j],j%2 if mode=='parity' else j,axis=-1)
                if mode=='reset':x=v.copy()
                yield [n,m,s,k,l,mode],p,probe(x,1,s),probe(x,2,s),pair(x,s),probe(x,2,s,-1)
