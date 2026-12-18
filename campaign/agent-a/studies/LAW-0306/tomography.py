from transport import *
from scipy.linalg import block_diag
def getrho(R,G,rng=None):
    N=len(R);K=N//2
    X=np.diag(R.diagonal()).astype(complex)
    for q in range(1,N):
        n=np.arange(-K,K+1-q)
        tau=pi*np.arange(G)/(G*q)
        # get the ensemble coherence from the forward conditional map
        T=shift(K,q)[:N];h=np.arange(-K,K+1)**2
        zz=[]
        for t in tau:
            U=np.exp(-1j*t*h)
            z=np.trace(T@(R*U[:,None]*U.conj()[None,:]))
            assert abs(z-coh(R,q,t))<1e-10
            if rng is not None:
                counts=rng.binomial(10000,np.clip((1+np.array([z.real,z.imag]))/2,0,1))
                line('quadrature',q,t,*counts)
                z=(2*counts[0]/10000-1)+1j*(2*counts[1]/10000-1)
            zz.append(z)
        x=np.exp(-1j*(2*q*n[:,None]+q*q)*tau)@np.array(zz)/G
        X+=np.diag(x,q)+np.diag(x.conj(),-q)
    return X
def neg(R):
    k=len(R)//2
    groups=[np.where(abs(np.arange(-k,k+1))==v)[0] for v in range(k+1)]
    val=sum(np.linalg.svd(R[np.ix_(i,j)],compute_uv=False).sum() for a,i in enumerate(groups) for j in groups[:a])
    D=np.zeros((len(R),k+1,len(R),k+1),complex)
    for i,j in np.ndindex(R.shape):D[i,abs(j-k),j,abs(i-k)]=R[i,j]
    d=len(R)*(k+1)
    assert abs((abs(np.linalg.eigvalsh(D.reshape(d,d))).sum()-1)/2-val)<1e-9
    assert abs(coh(R,1,0))<=sqrt(2)*val+1e-10
    return val
g=np.random.default_rng(306100)
for K in [1,2,3,4,5]:
    N=2*K+1
    for i in range(32):
        X=g.normal(size=(N,N))+1j*g.normal(size=(N,N))
        R=X@X.conj().T
        R/=R.trace()
        errors=[abs(getrho(R,G)-R).max() for G in [4*K+1,2*K]]
        assert max(errors)<1e-10
        line('mixed',K,i,*errors,abs(coh(R,1,0)),neg(R))
p=profile(3);R=np.outer(p,p)
Y=getrho(R,6,np.random.default_rng(306101))
line('shot error max Frobenius eigmin',abs(R-Y).max(),np.linalg.norm(R-Y),np.linalg.eigvalsh(Y)[0])
for j in range(7):line('row',j,*Y[j].real,*Y[j].imag)
for x in [np.array([1.,sqrt(2),1])/2,np.array([1.,0.,1])/sqrt(2)]:
    for R in [np.outer(x,x),np.diag(x*x)]:
        line('witness',coh(R,1,0).real,coh(R,2,0).real,neg(R))
# explicit gauge check: independent spin reference phase psi_q multiplies all samples
# and hides a linear-in-flux phase. A fixed q=1 scan cannot see coherence at gap 2.
D=np.exp(1j*.314*np.arange(7))
R=np.outer(p,p)
for q in range(1,7):
    for t in np.arange(9)*.05:
        assert abs(coh(R,q,t)-np.exp(1j*q*.314)*coh(R*D[:,None]*D.conj()[None,:],q,t))<1e-10
print('phase ambiguity passed')
