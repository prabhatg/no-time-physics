"""Retarded Wilson-contour scattering. One row per common history."""
import numpy as np
from scipy.sparse import csr_matrix
from common import diamonds
from shared import D,Ns,reps,get,phase
from numpy.linalg import norm

def sparse(i,j,v,m,n):
    return csr_matrix((v,(i,j)),shape=(m,n))
def unit(x):
    return x/np.maximum(norm(x,axis=1,keepdims=True),1.e-300)
def electric(P,E):
    t=P[:,0];q=P[:,1:];i,j=E.T
    return (t[i,None]*q[j]-t[j,None]*q[i])/2
def magnetic(P,E):
    i,j=E.T
    return np.cross(P[i,1:],P[j,1:])/2
def boost(P):
    Z=P.copy()
    Z[:,0]=(5*P[:,0]-3*P[:,1])/4
    Z[:,1]=(5*P[:,1]-3*P[:,0])/4
    return Z

class Trial:
    def __init__(self,P,R):
        self.P=P;self.R=R
        self.n,self.d=P.shape
        E,L,_=diamonds(R)
        self.E=E;i,j=E.T
        self.x=i[L[:,0]];self.y=j[L[:,1]]
        self.m=len(E);self.p=len(L)
        self.C=sparse(np.repeat(np.arange(self.p),4),L.ravel(),
              np.tile([1.,1.,-1.,-1.],self.p),self.p,self.m)
        self.G=sparse(np.repeat(np.arange(self.m),2),E.ravel(),
               np.tile([-1.,1.],self.m),self.m,self.n)
        assert (self.C@self.G).nnz==0
        self.norm=2*np.sqrt(np.bincount(L.ravel(),minlength=self.m)[L].max(axis=1))
        start=np.bincount(self.x,minlength=self.n)
        end=np.bincount(self.y,minlength=self.n)
        self.u,self.v=np.nonzero(R & (end[:,None]>0) & (start[None,:]>0))
        self.align=np.sqrt(start[self.v]/end[self.u])[:,None,None]
        self.out=R.astype(float)@start
        self.incoming=end@R.astype(float)
        self.ca=1/np.sqrt(np.maximum(1,self.out[self.y]))
        self.cb=1/np.sqrt(np.maximum(1,self.incoming[self.x]))
        self.bridges=int(end@self.out)
        self.z=phase(P)[i,j]
        self.exist=int(len(self.u)>0)
        self.modes=0;self.slab=np.zeros((self.m,0))
        self.read=np.zeros((self.m,0))
        self.ranks=[0,0]
        self.leak=0.
        if self.d==4:
            self.slab,self.read=self.ports()
        self.modes=self.slab.shape[1]
    def ports(self):
        E=electric(self.P,self.E)
        B=magnetic(self.P,self.E)
        A=[]
        for ix,mask in enumerate([self.P[self.y,0]<=1,self.P[self.x,0]>=1]):
            C=self.C[mask]
            el=C@E;mag=C@B
            V=mag-el@(np.linalg.pinv(el)@mag)
            J=C.T@V
            W,s,_=np.linalg.svd(J,full_matrices=False)
            self.ranks[ix]=int((s>1e-10).sum())
            if min(s)>1e-10:
                self.leak=max(self.leak,norm(E.T@W))
                A.append(W)
        if len(A)!=2:return np.empty((self.m,0)),np.empty((self.m,0))
        assert self.leak<1e-8
        return A
    def response(self,P,z,mode,J):
        flux=self.C@z
        magnetic_mode=mode=='vector'
        if magnetic_mode and self.d==2:return J.copy(),0.,0
        if magnetic_mode:
            M=unit(self.C@magnetic(P,self.E))
            B=M*(np.cos(flux)/self.norm)[:,None]
            n=unit(P[self.v,1:]-P[self.u,1:])
            assert np.allclose(norm(n,axis=1),1)
        else:B=(np.sin(flux)/self.norm)[:,None]
        def run(A,ledger=False):
            src=B[:,:,None]*(self.C@A)[:,None,:]
            closed=np.zeros((self.n,B.shape[1],J.shape[1]))
            np.add.at(closed,self.y,src*self.ca[:,None,None])
            bridge=closed[self.u]
            if magnetic_mode:
                across=bridge-n[:,:,None]*np.einsum('ip,ipk->ik',n,bridge)[:,None,:]
            else:across=bridge
            opened=np.zeros_like(closed)
            np.add.at(opened,self.v,across)
            dest=opened[self.x]*self.cb[:,None,None]
            Y=self.C.T@np.einsum('ip,ipk->ik',B,dest)
            if ledger:
                def energy(X):return (X*X).sum(axis=tuple(range(X.ndim-1)))
                # energy differences of each contraction, channel by channel
                cost=-np.diff(np.stack([energy(X) for X in (A,src,self.align*bridge,self.align*across,dest,Y)]),axis=0)
                assert cost.min()>-1e-9
                return Y,cost.sum(0)
            return Y
        A=J.copy();V=J
        for step in range(self.n):
            V=run(V)
            if not V.any():break
            A+=V
        else:raise AssertionError('noncausal cycle')
        U,cost=run(A,True)
        Y=A+U
        assert norm(A-U-J)<1e-10
        assert norm(self.G.T@Y)<1.e-9
        err=max(abs((Y*J).sum(0)-cost))
        assert err<1e-9
        return Y,err,step
    def score(self,r):
        i,j=self.E.T
        rng=np.random.default_rng([188405,self.d,self.n,r])
        if self.exist:
            a=np.flatnonzero(self.y==self.u[0])[0]
            b=np.flatnonzero(self.x==self.v[0])[0]
            assert self.R[self.y[a],self.x[b]]
        else:a=b=0
        if self.p==0:raise AssertionError('no contours')
        src=self.C[[a,b]].T.toarray()/2
        if not self.exist:src[:,1]=0
        v=self.C.T@rng.normal(size=(self.p,1));v/=norm(v)
        J=np.column_stack((src,self.slab,v));assert norm(self.G.T@J)<1e-10
        Z=boost(self.P)
        assert np.allclose(self.z,phase(Z)[i,j])
        g=rng.uniform(-np.pi,np.pi,self.n)
        gauge=np.angle(np.exp(1j*(self.z+self.G@g)))
        row=[self.d,self.n,r,self.m,self.p,self.bridges,self.exist,*self.ranks,self.modes,self.leak]
        for mode in ('scalar','vector'):
            Y,err,steps=self.response(self.P,self.z,mode,J)
            V,_,_=self.response(Z,self.z,mode,J)
            U,_,_=self.response(self.P,gauge,mode,J)
            F,_,_=self.response(self.P,np.zeros_like(self.z),mode,J)
            gauge_error=norm(Y-U)
            assert gauge_error<1e-10
            # Delayed outputs must start strictly after some driven edge ends.
            hit=np.flatnonzero(J[:,0])
            reachable=self.R[j[hit]][:,i].any(0)
            assert not ((Y-J)[~reachable,0]).any()
            amp=src[:,1]@Y[:,0];free=src[:,1]@F[:,0]
            assert norm(src.T@(Y-J)[:,:2]-np.array([[0.,0.],[amp,0.]]))<1e-10
            s=np.zeros(3)
            if self.modes:
                s=np.linalg.svd(self.read.T@(Y-J)[:,2:5],compute_uv=False)
            row.extend([amp,free,*(s.tolist()),norm((Y-J)[:,-1]),norm((V-Y)[:,-1]),
                        float(J[:,-1]@Y[:,-1]),err,gauge_error,steps])
        return row

if __name__=='__main__':
    print('d n r edges loops bridges exists left right modes leak | each model scalar then vector: pair free s1 s2 s3 gain boost work defect gauge steps')
    for d in D:
        for n in Ns:
            for r in reps:
                T=Trial(*get(d,n,r))
                print(*('%.10g'%x for x in T.score(r)),flush=True)
