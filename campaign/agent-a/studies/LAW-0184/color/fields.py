"""Joint Haar SU(3) and compact U(1) test. Two-flavor sea included by reweighting."""
import numpy as np, ctypes as ct, sys
from scipy.sparse import coo_matrix
from scipy.linalg.lapack import zgetrf,zgetri
from itertools import combinations
from pathlib import Path
p=ct.CDLL(sys.argv[1]+'/color.so')
p.proposal.argtypes=[np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS'),ct.c_double,ct.c_int]
hot=int(sys.argv[2]);seed=184910+10000*hot
rng=np.random.default_rng(seed)
p.init(seed)
A=(rng.random((256,4))-.5)*2*np.pi*hot
b=np.cosh(8*np.arcsinh(.10652/2))
I=np.eye(2);X=np.array([[0.,1],[1.,0]]);Z=np.diag([1.,-1]);Y=1j*X@Z
gamma=[np.kron(X,M) for M in (X,Y,Z)]+[np.kron(Z,I)]
coords=np.indices((4,)*4).reshape(4,-1)[::-1]
src=np.arange(256)
dst=np.array([src+4**i*(1-4*(u==3)) for i,u in enumerate(coords)])
pairs=list(combinations(range(4),2))
pos=np.argsort(np.argsort(coords.sum(0)%2,kind='stable'))
def setup():
    row=[];col=[];weight=[];link=[]
    for i in range(4):
        for sign in [1,-1]:
            a,d=(src,dst[i]) if sign==1 else (dst[i],src)
            E=-np.kron(np.eye(4)-sign*gamma[i],np.ones((3,3)))/2
            u,v=np.nonzero(E)
            row.extend((12*pos[a,None]+u).ravel())
            col.extend((12*pos[d,None]+v).ravel())
            weight.extend(((1-2*((i==3)&(coords[i]==3)))[:,None]*E[u,v]).ravel())
            link.extend(((0 if sign==1 else 1024*9)+9*(4*src[:,None]+i)+3*(u%3)+(v%3)).ravel())
    return np.array(row),np.array(col),np.array(weight),np.array(link)
row,col,weight,link=setup()
disp=(((coords[:,None,:]-coords[:,:,None])%4)*np.array([1,4,16,64])[:,None,None]).sum(0).ravel()
def adj(U):return U.swapaxes(-1,-2).conj()
def trace(U):return U.trace(axis1=-1,axis2=-2)/3
def haar(*shape):
    a=rng.normal(size=(*shape,3,3))+1j*rng.normal(size=(*shape,3,3))
    q,r=np.linalg.qr(a)
    d=r.diagonal(axis1=-1,axis2=-2)
    q*= (d/abs(d))[...,None,:]
    q[...,0]*=np.linalg.det(q)[...,None].conj()
    assert abs(np.linalg.det(q)-1).max()<2e-14
    return q
def solve(U,check=False):
    H=coo_matrix((weight*np.r_[U.ravel(),adj(U).ravel()][link],(row,col)),shape=(3072,3072)).tocsr()
    B=H[:1536,1536:];C=H[1536:,:1536];m=4.1
    S=(-C@B/m).toarray(order='F')
    S[np.diag_indices(1536)]+=m
    lu,ip,err=zgetrf(S,overwrite_a=True)
    assert not err
    z=lu.diagonal()
    assert abs(np.exp(1j*np.angle(z).sum())*(-1)**int((ip!=np.arange(1536)).sum())-1)<1e-9
    logw=2*np.log(abs(z)/m).sum()
    inv,err=zgetri(lu,ip,lwork=64*1536,overwrite_lu=True)
    assert not err
    top=-B@inv/m
    ee=-(C.T@top.T).T/m
    ee[np.diag_indices(1536)]+=1/m
    low=-(C.T@inv.T).T/m
    if check:
        test=np.block([[ee,top],[low,inv]])[:,::101]
        assert abs(H@test+m*test-np.eye(3072)[:,::101]).max()<1e-11
    def norm(a):return (abs(a.reshape(128,12,128,12))**2).sum((1,3))
    norms=np.block([[norm(ee),norm(top)],[norm(low),norm(inv)]])
    Z=np.bincount(disp,norms[np.ix_(pos,pos)].ravel())/256
    assert abs(Z[0])>.01
    # Orbit sums after averaging translations and reflections.
    R=np.fft.fftn(Z.reshape(4,4,4,4),axes=(1,2,3)).real
    out=[]
    for shell in range(4):
        Y=[]
        for subset in combinations(range(3),shell):
            ix=tuple(int(i in subset) for i in range(3))
            Y.append(R[(slice(None),)+ix])
        v=np.mean(Y,0)
        out.extend([v[0],(v[1]+v[3])/2,v[2]])
    return np.r_[logw,out]
moves=p.proposal(A,b,4608)
for it in range(int(sys.argv[3])):
    moves+=p.proposal(A,b,96)
    Q=haar(256,4)
    U=Q*np.exp(1j*A)[...,None,None]
    r=solve(U,it==0)
    if it==0:
        O=haar(256)
        s=solve(O[:,None]@U@adj(O[dst.T]))
        assert abs(s-r).max()<1e-10
    P=np.array([A[:,i]+A[dst[i],j]-A[dst[j],i]-A[:,j] for i,j in pairs])
    W=np.stack([trace(Q[:,i]@Q[dst[i],j]@adj(Q[dst[j],i])@adj(Q[:,j])) for i,j in pairs])
    L=Q[:,3].reshape(4,4,4,4,3,3)
    poly=trace(L[0]@L[1]@L[2]@L[3])
    hol=A[:,3].reshape(4,4,4,4).sum(0)
    adjoint=(9*abs(poly)**2-1)/8
    J=poly*np.exp(1j*hol)
    def near(z):return np.mean([(z*np.roll(z,1,i).conj()).real for i in range(3)])
    print(hot,it,moves,*('%.12g'%v for v in [np.cos(P).mean(),W.real.mean(),(W*np.exp(1j*P)).real.mean(),(W*np.exp(1j*P)).real.sum(),J.real.mean(),near(J),adjoint.mean(),near(adjoint),*r,W[[2,4,5]].real.sum(),W[[0,1,3]].real.sum()]),flush=True)
