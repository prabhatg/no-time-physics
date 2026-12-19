"""Finite tensor midpoint calculation. All coordinates supplied."""
import numpy as np
from scipy.linalg import helmert,eigh,solve_triangular
from scipy.special import k0,y0,j0
from numpy.linalg import norm
from band import algebra
pi=np.pi
def reduced(n,L,m):
    M=n*L
    # Bin-integrated causal kernel G0=K⊗K/2.
    K=np.tril(np.ones((M,M)))-np.eye(M)/2
    H=helmert(M).T
    i,j=np.indices((M,M)).reshape(2,-1)
    B=np.column_stack([np.ones(M*M)/M,H[i]/np.sqrt(M),H[j]/np.sqrt(M)])
    def apply(A):
        a=A.reshape(M,M,-1)
        v=a.cumsum(0)-a/2
        return (v.cumsum(1)-v/2).reshape(A.shape)
    C=B.T@apply(B)/2
    S=C.T-C
    # Solve (I + m² K⊗K/n²) X = B by block forward substitution.
    d=(m/n)**2
    R=np.eye(M)+d/2*K
    accum=np.zeros((M,2*M-1))
    X=np.empty_like(B)
    for row in range(M):
        z=slice(row*M,row*M+M)
        X[z]=solve_triangular(R,B[z]-d*accum,lower=True)
        accum+=X[z].cumsum(0)-X[z]/2
    assert norm(X+d*apply(X)-B)<1e-8
    if M<15:
        G=np.kron(K,K)/2
        V=solve_triangular(np.eye(M*M)+2*d*G,G,lower=True)
        assert norm(V.T-V-X@S@X.T)<1e-9
    Q,R=np.linalg.qr(X,mode='reduced')
    D=R@S@R.T
    e,U=eigh(1j*(D-D.T)/2)
    inner=(abs(2*i+1-M)<n)&(abs(2*j+1-M)<n)
    return e,Q[inner]@U
def test(n,L,m):
    e,B=reduced(n,L,m)
    grid=(2*np.arange(n)+1-n)/n
    u,v=np.meshgrid(grid,grid,indexing='ij')
    u=u.ravel();v=v.ravel(); t=(u+v)/2;x=(u-v)/2
    a=np.subtract.outer(u,u);b=np.subtract.outer(v,v)
    inv=a*b; q=m*np.sqrt(abs(inv))
    keep=inv!=0
    ref=np.zeros_like(q,dtype=complex)
    ref[inv<0]=k0(q[inv<0])/(2*pi)
    tim=inv>0
    ref[tim]=(-y0(q[tim])-1j*np.sign(a[tim])*j0(q[tim]))/4
    def err(W):return norm((W-ref)[keep])/norm(ref[keep])
    def state(mask):return (B[:,mask]*e[mask])@B[:,mask].conj().T
    uncut=err(state(e>0))
    W=state(e>=L*n*n/(64*pi))
    D=W.imag*2;V=W.real
    s,U=eigh(-D@D)
    P=U[:,s>=(n*n/(64*pi))**2]
    P,G,_,_,meta=algebra((P,P.T@D@P,P.T@V@P,len(e)),0)
    obs=P@G@(P.T@(np.sin(m*t)/m))
    goal=pi*(1-x*x-t*t)*np.cos(m*t)
    mid=abs(x)+abs(t)<.8
    gain=obs[mid]@goal[mid]/(goal[mid]@goal[mid])
    return [n,L,m,uncut,err(W),P.shape[1],meta[3],gain,norm((obs-goal)[mid])/norm(goal[mid])]
reduced(6,2,1.)
for n in (12,20):
    for L in (2,4,8):
        for m in (.5,1.,2.):
            print(*test(n,L,m),flush=True)
