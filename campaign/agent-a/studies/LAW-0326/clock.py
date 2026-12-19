import numpy as np
from scipy.stats import poisson
from itertools import permutations
from scipy.special import softmax,gammaln,logsumexp
from scipy.optimize import minimize_scalar,brentq
def host():
    rows=[]
    for n in range(3,8):
        P=np.array(list(permutations(range(n))))
        C=np.triu((P[:,:,None]<P[:,None,:]).astype(int),1)
        k=C@C
        a=np.array([((k==i)*C).sum((1,2)) for i in range(3)])
        act=n-2*a[0]+4*a[1]-2*a[2]
        f=C.sum((1,2))*2/(n*(n-1))
        rows.append(np.c_[n+0*f,act,f,a.T])
    return np.vstack(rows)
a=np.loadtxt('patch.dat')
dist=np.bincount(a[:,:4].sum(1).astype(int),weights=a[:,4])
X=host();n=X[:,0]
base=np.bincount(n.astype(int)-3,weights=softmax(n*np.log(5)-2*gammaln(n+1)-.05*X[:,1]))
k=np.arange(3,8)
def prior(j,b):
    return softmax(np.log(base)-2*b*np.asarray(j)[:,None]*np.sqrt(k/5),axis=1)@k
def rate(j,r,b=.1):
    return np.sqrt(1-2*(1+b*j)/r)
rng=np.random.default_rng(32691)
obs=[]
for arm in [1,0,-1]:
    j=arm*np.arange(5)
    print('placement',arm,'old delta',dist@prior(j,1)-base@k,'relative near',dist@rate(j,6)/rate(0,6)-1,
          'gradient delta',dist@(rate(j,6)/rate(j,12))-rate(0,6)/rate(0,12))
    hits=rng.choice(5,4096,p=dist)
    # Killing energy units. Pump paid by the apparatus in the same shell.
    detector=.1*hits;drive=.0465*hits;depletion=(1-arm)*detector
    net=detector+drive-drive-depletion
    assert np.allclose(net,.1*hits*arm)
    # Rest of system balances the net energy outside the measured radii.
    a,b=[rng.poisson(250*rate(arm*hits,r)) for r in (6,12)]
    pred=rate(arm*hits,6).sum()/rate(arm*hits,12).sum()
    y=a.sum()/b.sum();se=y*np.sqrt(1/a.sum()+1/b.sum())
    print('ratio given hits, simulated, SE and nonzero records',pred,y,se,np.sum(hits>0))
    assert abs(y-pred)<5*se
    obs.append(np.c_[np.full(len(hits),arm),hits,a,b])
Z=np.vstack(obs)
np.savetxt('records.dat',Z,fmt='%d')
j,y=Z[:,0]*Z[:,1],Z[:,2]
def aic(fn,k=0):return 2*k-2*poisson.logpmf(y,250*fn).sum()
def old(b):return rate(0,6)*prior(j,b)/(base@k)
for name,model,value in [('GR',lambda b:rate(j,6,b),.1),('old',old,1)]:
    p=minimize_scalar(lambda b:aic(model(b),1),method='bounded',bounds=(0,.49 if name=='GR' else 2))
    print('near AIC fixed, fitted, slope',name,aic(model(value)),p.fun,p.x)
print('frozen AIC',aic(rate(0,6)),'responsive metric AIC',aic(rate(j,6)))
print('analytic single transfer',rate(1,6)/rate(1,12),rate(0,6)/rate(0,12))
