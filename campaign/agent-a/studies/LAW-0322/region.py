from induce import *
def region(per):
    C=adj(per);n=len(C);K=response(C,1,n)
    D=1j*(K-K.T)
    e,U=np.linalg.eigh(D)
    a=np.array_split(np.arange(n),3)[1]
    W=(U[a]*np.maximum(e,0))@U[a].conj().T
    z,Q=np.linalg.eigh(D[np.ix_(a,a)])
    keep=abs(z)>1e-9
    block=Q[:,keep].conj().T@W@Q[:,keep]
    lam=np.linalg.eigvals(block/z[keep,None])
    assert max(abs(lam.imag),default=0)<1e-6
    w=lam.real
    val=xlogy(w,abs(w)).sum()
    return val,sum(~keep),np.linalg.norm(W@Q[:,~keep])
for n in (30,50,80):
    rng=np.random.default_rng(322800+n)
    R=np.array([region(rng.permutation(n)) for _ in range(4096)])
    A=np.loadtxt('test%d.dat'%n)
    p=softmax(-.05*A[:,7]);q=softmax(-.05*A[:,7]-R[:,0])
    print('region n entropy ESS zero support mismatch, ordering fraction delta and SE',fmt([n,p@R[:,0],ess(q),sum(R[:,2]>1e-8),*pair(A[:,0],p,q)]))
