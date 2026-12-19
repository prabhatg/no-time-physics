from grow import *
from scipy.linalg import solve_triangular
from scipy.special import softmax,logsumexp
from math import comb
from scipy.special import j0
def sample(p):
    n=len(p);C=adj(p).astype(float);I=np.eye(n)
    K=solve_triangular(I+C/(2*n),C/2)
    H=I+K-K.T
    layers=np.bincount((C@C)[C>0].astype(int),minlength=4)
    ld=lambda X:np.linalg.slogdet(X)[1]
    source=np.ones(n)
    endpoint=(1-solve_triangular(I+C/(2*n),source).sum()/(2*n))/2
    return [C.sum()/comb(n,2),*layers[:4],height(p),endpoint,ld(H),ld(I+K@K.T),ld(I+(K-K.T)/n),ld(I+K@K.T/n**2)]
for n in (30,50,80,160):
    rng=np.random.default_rng(323690+n)
    A=np.array([sample(rng.permutation(n)) for _ in range(512)])
    save('scale%d.dat'%n,A)
    m=A[:,6].mean()
    print('n flat order, KG endpoint mean SE continuum',n,fmt([A[:,0].mean(),m,A[:,6].std(ddof=1)/np.sqrt(512),.5*j0(np.sqrt(2))]))
    for name,x in zip('old local normOld normLocal'.split(),A[:,7:].T):
        p=softmax(-x);y=A[:,0]
        dif=p@y-y.mean()
        err=np.linalg.norm(p*(y-p@y)-(y-y.mean())/len(y))
        print(name,'survival ESS shift SE',fmt([np.exp(logsumexp(-x))/len(y),1/(p@p),dif,err]))
        if n==80:
            X=np.c_[np.ones(len(y)),A[:,1:5]]
            t=np.linalg.lstsq(X[:256],x[:256],rcond=None)[0]
            test=x[256:]-X[256:]@t
            S=n-2*A[:,1]+4*A[:,2]-2*A[:,3]
            print('fit slopes R2 BDcorr',fmt([*t[1:],1-test@test/(256*x[256:].var()),np.corrcoef(x,S)[0,1]]))
