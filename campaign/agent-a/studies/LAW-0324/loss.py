from growth import *
from scipy.linalg import cholesky
def tagged(r,g):
    C=perm(r,g)[0]
    B=np.zeros((r+1,r+1));B[:r,:r]=C;B[:r,r]=1
    K=solve_triangular(np.eye(r+1)+B/12,B*.5)
    diag=np.diag(cholesky(np.eye(r+1)+K.T@K))
    p=np.exp(-2*np.log(diag).sum())
    assert p<=.8**np.trace(C,offset=1)+1e-10
    return p
def study():
    rng=np.random.default_rng(324922)
    A=np.array([[tagged(r,rng) for _ in range(128)] for r in range(161)])
    save('tagged.dat',A)
    H=np.r_[0,np.cumsum(1/np.arange(1,1025))]
    print('coefficient through 160, SE, tail cap',fmt(A.sum(0).mean(),sem(A.sum(0)),20*.9**80))
    for n in (64,256,1024):
        weights=(H[n]-H[:161]).clip(0)
        b=weights@A
        print(n,'expected SE',fmt(b.mean(),sem(b)))
    for n in (64,256,1024):
        rows=[]
        for _ in range(512 if n==64 else 32):
            u=np.sort(rng.random(n));v=rng.random(n)
            C=np.triu(v[:,None]<v,1);xi=(rng.normal(size=n)+1j*rng.normal(size=n))/np.sqrt(2);U=rng.random(n)
            t=np.ones(n)/12
            if n==64:
                a=thin(C,xi,U,t);b=thin(C,xi,U,t+.25*(np.maximum(u,v)<.25))
                def read(J):return np.array(stats(C[np.ix_(J,J)])+box(C,J&(np.maximum(u,v)<.5)))
                rows.append(read(b)-read(a))
            else:
                # The latent field still uses the original t. Attenuate at the detector only.
                a=thin(C,xi,U,t,1/n)
                rows.append(stats(C[np.ix_(a,a)]))
        R=np.array(rows)
        print(n,'changed' if n==64 else 'scaled',sum(np.any(R!=0,axis=1)),fmt(*R.mean(0),*sem(R)))
if __name__=='__main__':study()
