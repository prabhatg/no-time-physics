"""Dimensionless late-row operator h D. Shared earlier/later indices reversed on entry."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
import shared
from scipy.linalg import eigh

def countframe(R,d):
    n=len(R)
    p=2*((1+R.sum(0))/(n+2))**(1/d)
    f=2*((1+R.sum(1))/(n+2))**(1/d)
    t=(p*p-f*f)/4
    r2=(1+t)**2-p*p
    # Remove scalar temporal and radial profiles before choosing spatial axes.
    A=np.column_stack([np.ones(n),t,t*t,r2,t**3,t*r2])
    Q=np.linalg.qr(A,mode='reduced')[0]
    H=np.hstack((R,R.T)).astype(float)
    H-=Q@(Q.T@H)
    e,v=eigh(H@H.T,subset_by_index=(n-d,n-1))
    assert e[1]>1e-12 and e[1]-e[0]>1e-8
    scale=(n*d/((d+1)*(d+2)))**.5
    return np.column_stack([1+t,v[:,1:]*scale])

def align(X,P):
    # Scoring alone. Rotation/reflection of the supplied probes, no scale fit.
    U,_,V=np.linalg.svd(P[:,1:].T@X[:,1:],full_matrices=False)
    return np.column_stack([P[:,0],P[:,1:]@(U@V)])

def sigma(d):
    if d==2:return np.ones((2,1,1),complex)
    return np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)

class Rule:
    def __init__(self,R,X):
        n,d=X.shape
        self.n,self.d,self.s=n,d,d//2
        self.h=(shared.volume(d)/n)**(1/d)
        self.S=sigma(d)
        active=[];js=[];ix=[];coeff=[]
        dt=X[:,0]
        k=2*d+2
        for j in range(n):
            ids=np.flatnonzero(R[:,j])
            if len(ids)<k:continue
            z=np.partition(dt[ids],len(ids)-k)[len(ids)-k]
            ids=ids[dt[ids]>=z-1e-12]
            assert np.all(dt[ids]<dt[j])
            A=np.column_stack([np.ones(len(ids)),(X[ids]-X[j])/self.h])
            U,e,V=np.linalg.svd(A,full_matrices=False)
            if e[-1]<1e-9*e[0]:continue
            B=V.T@(U.T/e[:,None])
            assert abs(B@A-np.eye(d+1)).max()<1e-7
            B[1]-=B[0]
            coeff.append(np.einsum('ai,abc->ibc',B[1:],self.S))
            js.extend([j]*len(ids));ix.extend(ids);active.append(j)
        assert active
        self.j,self.i,self.w=np.array(js),np.array(ix),np.concatenate(coeff)
        self.a=np.array(active)
        self.cut=np.nonzero(np.r_[True,np.diff(self.j)!=0])[0]
        assert np.array_equal(self.j[self.cut],self.a)
        # All spin columns tested on affine data in the frame used to build D.
        q=np.column_stack([np.ones(n),X])
        ref=self.h*np.concatenate([np.zeros_like(self.S[:1]),self.S])
        self.affine=abs(self.act(q)-ref[None]).max()
        assert self.affine<1e-7

    def act(self,x):
        v=x[self.i,:,None,None]*self.w[:,None,:,:]
        return np.add.reduceat(v,self.cut,axis=0)+x[self.a,:,None,None]*self.S[0]

    def matrix(self,U):
        n,s=self.n,self.s
        B=np.eye(n*s,dtype=complex)
        B.reshape(n,s,n,s)[self.j,:,self.i,:]=self.w*U[self.i,self.j,None,None]
        return B

    def waves(self,P):
        # Both signs along each signed spatial axis. u+,u- fix helicity.
        ns=self.d-1
        dirs=np.vstack([np.eye(ns),-np.eye(ns)])
        out=[]
        for k in [1.,2.]:
            phase=np.exp(1j*k*(P[:,1:]@dirs.T-P[:,0,None]))
            r=self.act(phase)/(2*k*self.h)
            mm=[]
            for i,u in enumerate(dirs):
                _,w=eigh(np.einsum('a,abc->bc',u,self.S[1:]))
                if self.d==2:
                    # Single right mover in 1+1. Left moving direction probes mismatch.
                    mm.append(np.mean(abs(r[:,i])**2))
                else:
                    mm.append(np.mean(np.sum(abs(r[:,i]@w)**2,axis=1),axis=0))
            if self.d==2:out.extend(np.sqrt(mm))
            else:out.extend(np.sqrt(np.mean(mm,axis=0))[::-1])
        # High-k static probe. Minimize over a single input spinor per wave.
        radii=np.linspace(.6,1.4,17)*np.pi
        v=(radii[:,None,None]*dirs[None]).reshape(-1,ns)
        r=self.act(np.exp(1j*P[:,1:]@v.T/self.h))
        H=np.einsum('nqba,nqbc->qac',r.conj(),r)/len(self.a)
        out.append(np.sqrt(np.linalg.eigvalsh(H)[:,0].min()))
        return np.array(out)
