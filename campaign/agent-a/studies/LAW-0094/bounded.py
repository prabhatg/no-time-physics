import numpy as np, ctypes as ct, math, json
from scipy.special import jv
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
lib=ct.CDLL('./step.so')
arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib.evolve.argtypes=[ct.c_int,ct.c_int,arr,arr,arr,arr]
lib.evolve.restype=None
def matrix(mode):
    V=np.zeros((2,5,5))
    V[0,1,0]=V[1,2,0]=np.arctan(3.)
    V[1,3,1]=V[0,4,2]=np.arctan(2.)
    Q=expm(V-V.swapaxes(1,2))
    if mode=='free': Q[:]=np.eye(5)
    if mode=='single': Q[1]=np.eye(5)
    return Q
def run(M,T,D,bw,mode='pair',origin=48):
    x=np.arange(-M,M+1)
    n=len(x)
    U=matrix(mode)
    psi=np.zeros((5,n,n))
    psi[0]=np.exp(-((x[None,:]+origin)*.18*bw)**2-((x[:,None]+origin+D)*.24*bw)**2)
    psi/=np.linalg.norm(psi)
    B=2*jv(np.arange(0,int(2*T)+100),2*T)
    B[0]/=2
    out=np.empty_like(psi)
    lib.evolve(n,len(B),B,U,psi,out)
    if M<20:
        # Direct complex Hamiltonian constructed without the phase transformation.
        def link(axis):
            V=diags(np.full(n-1,-.5),-1,shape=(n,n))
            edge=diags(np.eye(1,n-1,M)[0]*(-.5),-1,shape=(n,n))
            def extend(g): return kron(g,eye(n)) if axis else kron(eye(n),g)
            return kron(eye(5),extend(V))+kron(U[axis]-np.eye(5),extend(edge))
        H=link(0)+link(1)
        H=(H+H.T).tocsr()
        phase=1j**(x[None,:]+x[:,None])
        full=expm_multiply((-1j*T)*H,(psi*phase).ravel())
        print('direct error',max(abs((out*phase).ravel()-full)))
        assert np.linalg.norm((out*phase).ravel()-full)<1e-10
    P=out**2
    levels=P.sum(axis=(1,2))
    assert abs(sum(levels)-1)<1e-8
    # outside strip x,y not in [-2,3] and channels irrespective of position
    left=x< -2
    right=x>3
    dirs=[P[:,u][:,:,v].sum(axis=(1,2)) for u,v in [(right,right),(left,right),(right,left),(left,left)]]
    near=levels-np.sum(dirs,axis=0)
    v=np.r_[levels,np.array(dirs).ravel(),near]
    return v
if __name__=='__main__':
    run(11,9,1,1,origin=5)
    Q,R=matrix('pair')
    print('commutator norm',np.linalg.norm(Q@R-R@Q),'orthogonality',np.linalg.norm(Q.T@Q-np.eye(5)))
    data=[]
    for mode in ['free','single','pair']:
        for D,bw in ([(0,1)] if mode!='pair' else [(-18,1),(0,1),(18,1),(0,.6),(0,1.5)]):
            for M,t in ([(152,120)] if mode!='pair' else [(152,94),(152,120),(180,120),(180,148)]):
                v=run(M,t,D,bw,mode)
                data.append([[mode,D,bw,M,t],v.round(14).tolist()])
                p=v[3]+v[4]
                C=np.sqrt(3)/4*np.array([p,v[3]-v[4]])
                J=np.outer(C,[-np.sqrt(20/3),np.sqrt(28/3)])
                pred=np.sqrt(3)/4*.72*np.array([1.,np.sign(D)])
                err=max(abs(p-.72),max(abs(C-pred))*np.sqrt(28/3))
                back=v[10:25].sum()
                print(mode,D,bw,M,t,'pair %.8f back %.8f near %.8f'%(p,back,v[-5:].sum()),'C',C,'J',J.ravel(),'worst',err,flush=True)
    json.dump(data,open('lattice.json','w'))
