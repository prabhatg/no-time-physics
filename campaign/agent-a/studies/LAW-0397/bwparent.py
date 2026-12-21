"""Exploratory finite-circle entanglement-guided parent fit, same wave functions as rings.py."""
from rings import make_ops, np, eigsh
from scipy.linalg import eigh, eigvalsh
from scipy.special import entr, logsumexp, softmax
from scipy.optimize import root, brentq

def weighted(N,L,r):
    a=np.pi/N
    labels=np.arange(1<<L)
    op=np.zeros((1<<L,1<<L))
    for j in range(L-r):
        x=j+.5*(1+r)
        weight=np.sin(a*x)*np.sin(a*(L-x))/(a*np.sin(a*L))
        flip=((labels>>j)^(labels>>(j+r)))&1
        perm=labels^(flip*((1<<j)|(1<<(j+r))))
        op[labels,perm]+=.5*weight
        op[labels,labels]-=.25*weight
    return op

def fit(N,L,j,psi):
    op=np.array([weighted(N,L,r) for r in [1,2]])
    mat=psi.reshape((-1,1<<L))
    rho=mat.T@mat
    entropy=sum(entr(np.maximum(eigvalsh(rho),0)))
    moments=np.einsum('ijk,kj->i',op,rho)
    def obj(x):
        e,U=eigh(x[0]*op[0]+x[1]*op[1])
        f=x@moments+logsumexp(-e)-entropy
        gradient=moments-np.einsum('ijk,kj->i',op,(U*softmax(-e))@U.T)
        return f,gradient
    # Fix physical ratio j, optimize one scale.
    ray=np.array([1.,j])
    t=brentq(lambda a:obj(ray*a)[1]@ray,.01,25.)
    fixed=obj(ray*t)[0]
    u=root(lambda x:obj(x)[1],ray*t,tol=1e-10)
    f,grad=obj(u.x)
    assert np.linalg.norm(grad)<1e-8 and -1e-8<f<=fixed+1e-8
    print('%2d %2d %.2f %.6f %.6f %.6f %.6f'%(N,L,j,t,fixed,u.x[1]/u.x[0],f))

if __name__=='__main__':
    print('N L j scale(true ratio) KL_true ratio_fit KL_fit')
    for N in (14,16,18,20):
        H,_,_,basis=make_ops(N)
        seed=np.random.default_rng(1000+N).standard_normal(len(basis))
        for j in (0.,.05,.1,.2):
            _,V=eigsh(H[0]+j*H[1],k=2,which='SA',tol=2e-13,ncv=24,v0=seed)
            psi=np.zeros(1<<N)
            psi[basis]=V[:,0]
            for L in ([6] if N<16 else [6,8]):
                fit(N,L,j,psi)
