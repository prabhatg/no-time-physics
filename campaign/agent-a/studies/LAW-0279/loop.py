"""Static, filled-principal-band phase Hessian. Dimensionless sites and periods."""
import numpy as np
from scipy.linalg import schur
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.])
M=.6;C=.8
def dag(v):return v.conj().swapaxes(-1,-2)
def block(a,b,c,d):
    a,b,c,d=np.broadcast_arrays(a,b,c,d)
    return np.concatenate([np.concatenate([a,b],-1),np.concatenate([c,d],-1)],-2)
def ext(v):return v[...,None,None]
def shift(k,u):return ext(np.cos(k))*I-1j*ext(np.sin(k))*u
def rot(k,e,j=0):
    # B+ B− = diag(exp(-2ik),exp(2ik)). Link T=e^(-ik+iA)
    k=ext(k);c=np.cos(e);s=np.sin(e)
    t=np.exp(-2j*k)*(2j)**j
    a=(c*c if j==0 else 0)-s*s*t
    b=-2j*c*s*np.cos(k-j*np.pi/2)
    return block(a*I,b*I,b*I,a.conj()*I)@np.kron(shift(np.array(-2*e),X),I)
def data(k,e):
    x,y,z=k.T
    L=rot(x,e);R=rot(y,e)@rot(z,e)
    B=shift(y,Y)@shift(z,Z)
    W=shift(x,X)@B
    U0=block(C*W,-1j*M*I,-1j*M*I,C*dag(W))
    U=L@R@U0
    lam,V=np.linalg.eig(U)
    order=np.argsort(-lam.imag,axis=1)
    lam=np.take_along_axis(lam,order,1)
    V=np.take_along_axis(V,order[:,None,:],2)
    # Orthogonalize the occupied and empty subspaces at degeneracies
    V=np.linalg.qr(V)[0]
    assert np.max(abs(U@V-V*lam[:,None,:]))<2e-10
    assert np.all(lam[:,1].imag>1e-6) and np.all(lam[:,2].imag< -1e-6)
    return L,R,B,U0,lam,V
def kernel(k,e,kind,h,N,d):
    # all y,z contained in chunk. Pair incoming momenta with p+q and p-q.
    x=k[:,0]
    def roll(v,r=1):
        return np.roll(v.reshape((-1,N,N)+v.shape[1:]),-h*r,axis=kind+1).reshape(v.shape)
    L,R,B,U0,lam,V=d
    L1=rot(x,e,1) if kind==0 else 0*L
    L2=rot(x,e,2) if kind==0 else 0*L
    X0=shift(x,X)
    A1=1j*X@X0 if kind==0 else -1j*ext(np.sin(x))*Y
    A2=-X0 if kind==0 else 1j*ext(np.sin(x))*X
    def D(A,r,t):return block(C*A@roll(B,t),0*I,0*I,C*dag(roll(B,r))@dag(A))
    H=L2@R@U0+L@R@D(A2,0,0)
    tr=np.zeros(len(k),complex)
    for r in [1,-1]:
        R1=roll(R,r)
        D1=D(A1,r,0)
        H+=L1@R1@D1
        V1=roll(V,r)
        F=dag(V1)@(L1@R@U0+L@R1@D1)@V
        G=dag(V)@(L1@R1@roll(U0,r)+L@R@D(A1,0,r))@V1
        T=(G*F.swapaxes(-1,-2))[:,:2,:]
        a=lam[:,:2,None];b=roll(lam,r)[:,None,:]
        tr+=np.sum(T[:,:,:2]*(-.5)/(a*b[:,:,:2]),axis=(1,2))
        tr+=np.sum(T[:,:,2:]/(a*(a-b[:,:,2:])),axis=(1,2))
    tr+=np.sum((dag(V)@H@V).diagonal(axis1=1,axis2=2)[:,:2]/lam[:,:2],axis=1)
    return -np.sum(tr.imag),np.min(abs(lam.imag))
def batch(N,e):
    agg=np.zeros((2,3));gap=1.
    w=2*np.pi*np.arange(N)/N
    for x in np.array_split(w,max(1,N//4)):
        k=np.stack(np.meshgrid(x,w,w,indexing='ij'),-1).reshape(-1,3)
        d=data(k,e)
        for kind in range(2):
            for h in range(3):
                f,g=kernel(k,e,kind,h,N,d)
                agg[kind,h]+=f;gap=min(gap,g)
    agg/=N**3
    slope=(agg[:,1:]-agg[:,0:1])/(4*np.sin(w[1:3]/2)**2)
    return [[N,e,kind,gap,*agg[kind],*slope[kind]] for kind in range(2)]
if __name__=='__main__':
    print('N epsilon probe(0=A,1=h) min_abs_sinE K0 K1 K2 gradient1 gradient2')
    for N in [4,12,24,48]:
        for e in [0,.04,-.04,.08,-.08]:
            for row in batch(N,e):
                if e==0:assert max(abs(x) for x in row[4:])<1e-9
                print(*[('0' if abs(x)<1e-11 else '%.8g'%x) for x in row],flush=True)
