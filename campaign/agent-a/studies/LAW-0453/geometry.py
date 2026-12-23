"""Metric recovery from raw curvature and independent algebraic checks."""
import itertools as it
import numpy as np
from scipy.optimize import minimize
def eps(n):
    z=np.zeros((n,)*n)
    for a in it.permutations(range(n)):
        z[a]=(-1)**sum(x>y for j,x in enumerate(a) for y in a[j+1:])
    return z
E=eps(4)
S=eps(3)
def triple(e):
    return np.array([np.outer(e[0],e[i])+np.outer(e[j],e[k]) for i,j,k in
                     [(1,2,3),(2,3,1),(3,1,2)]])
def wedge(B):
    return np.einsum('abcd,iab,jcd->ij',E,B,B)/4
def urb(B):
    return np.einsum('ijk,abcd,ima,jbc,kdn->mn',S,E,B,B,B,optimize=True)/12
def square(X):
    s,U=np.linalg.eigh(X)
    assert min(s)>0
    return (U*np.sqrt(s))@U.T
def recover(F):
    X=wedge(F)
    r=square(X)
    P=r/np.trace(r)
    B=np.einsum('ij,jab->iab',np.linalg.inv(P),F)
    # Λ=1. In a positively oriented frame B∧B=2V I.
    V=np.trace(wedge(B))/6
    return X,P,B,V
def curvature(n):
    # Independent entries of a symmetric map on bivectors. Impose cyclic Bianchi.
    pair=list(it.combinations(range(n),2))
    slots=list(it.combinations_with_replacement(range(len(pair)),2))
    tensors=[]
    for a,b in slots:
        A=np.zeros((len(pair),n,n))
        for r,(i,j) in enumerate(pair):A[r,i,j],A[r,j,i]=1,-1
        R=np.einsum('ab,cd->abcd',A[a],A[b])
        if a!=b:R=R+R.transpose(2,3,0,1)
        tensors.append(R)
    R=np.array(tensors)
    C=R+R.transpose(0,1,3,4,2)+R.transpose(0,1,4,2,3)
    B=C.reshape(len(R),-1)
    ric=np.einsum('nabac->nbc',R).reshape(len(R),-1)
    dims=(len(R)-np.linalg.matrix_rank(B),len(R)-np.linalg.matrix_rank(np.c_[B,ric]))
    print('dimension Riemann Weyl',n,*dims)
    assert dims==((6,0) if n==3 else (20,10))
def main():
    rng=np.random.default_rng(453)
    for _ in range(64):
        e=np.eye(4)+rng.normal(0,.12,(4,4))
        assert np.linalg.det(e)>.1
        A=triple(e)
        A=A-A.swapaxes(1,2)
        x=rng.uniform(.2,2,3)
        U=np.linalg.qr(rng.normal(size=(3,3)))[0]
        M=(U*(x/x.sum()))@U.T
        F=np.einsum('ij,jab->iab',M,A)
        X,P,B,V=recover(F)
        target=e.T@e
        assert np.max(abs(P-M))<1e-9
        assert np.max(abs(wedge(B)-2*V*np.eye(3)))<1e-9
        assert abs(V-np.linalg.det(e))<1e-9
        assert abs(urb(B)/V-target).max()<1e-9
        O=np.linalg.qr(rng.normal(size=(3,3)))[0]
        X2,P2,B2,V2=recover(np.einsum('ij,jab->iab',O,F))
        assert abs(P2-O@P@O.T).max()<1e-9
        assert abs(urb(B2)/V2-target).max()<1e-9
        # First variation of the reduced cost
        Y=rng.normal(size=(3,3)); Y=(Y+Y.T)/2
        fun=lambda z:np.trace(square(X+z*Y))**2
        diff=lambda h:(fun(h)-fun(-h))/(2*h)
        assert abs((4*diff(1e-6)-diff(2e-6))/3-np.trace(np.linalg.solve(P,Y)))<2e-6
    print('64 SPD samples passed 1e-9 geometry and 2e-6 derivative checks')
    for a in (1.,2.):
        e=np.diag([a,1/a,1.,1.])
        B=triple(e);B=B-B.swapaxes(1,2)
        print('scale X_diag metric_diag',a,*np.diag(wedge(B)),*np.diag(urb(B)))
    for n in [3,4]:curvature(n)
    v=np.array([1,1j,0]);N=np.outer(v,v)
    assert abs(N@N).max()==0 and np.trace((np.eye(3)+17*N)@(np.eye(3)+17*N))==3
    print('nilpotent wave invisible to quadratic trace')
    # Linear TT count, k along z
    g=np.array([np.eye(3)[i][:,None]*np.eye(3)[j] for i,j in it.combinations_with_replacement(range(3),2)])
    g=(g+g.transpose(0,2,1))/2
    assert 6-np.linalg.matrix_rank(np.c_[g[:,:,2],np.trace(g,axis1=1,axis2=2)])==2
    print('spatial TT dimension 2')
if __name__=='__main__':main()

def planes():
    # Supplement after #960. Euclidean algebraic curvature, six disjoint
    # interrogations of one point in a fixed labelled coframe.
    pairs=list(it.combinations(range(4),2))
    def record(ks):
        h=.025
        traces=[];signed=[]
        Ric=np.zeros((4,4))
        for (a,b),k in zip(pairs,ks):
            J=np.zeros((4,4))
            J[a,b]=1;J[b,a]=-1
            U=np.eye(4)+np.sin(h*k)*J+(1-np.cos(h*k))*(J@J)
            traces.append(np.trace(U))
            z=np.arctan2(U[a,b],U[a,a])/h
            signed.append(z)
            Ric[a,a]+=z;Ric[b,b]+=z
        return np.array(traces),np.array(signed),np.diag(Ric)
    a=record([2,-1,-1,-1,-1,2]);b=record([2,1,1,1,1,2])
    assert np.allclose(a[0],b[0],rtol=0,atol=1e-13)
    assert abs(a[2]).max()<1e-12 and abs(b[2]-4).max()<1e-12
    assert np.allclose(a[1]**2,b[1]**2)
    for x in (a,b):print('matched traces, signed planes and Ricci',*np.rint(x[1]).astype(int),*np.rint(x[2]+0.0).astype(int))
if __name__=='__main__':planes()
