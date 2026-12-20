import numpy as np
from scipy.special import expit
from scipy.stats import binom
def rise(x):
    t=np.clip(x,1e-9,1-1e-9)
    return expit(1/(1-t)-1/t)
rng=np.random.default_rng(34054)
boot=np.random.default_rng(34055)
with open('shell.dat','w') as file:
 for R in (6,9,12):
    arr=[]
    ks=np.array([.25,R**(-.25),1/R])
    eps=(1/(R*ks))**4
    table=binom.pmf(np.arange(4),np.arange(6000)[None,:,None],eps[:,None,None])@np.array([1,-9,16,-8])
    for j in range(256):
        n=rng.poisson(np.pi*R**4/24)
        v=rng.random(n)**.25;u=v*(1-rng.random(n)**(1/3))
        t=(u+v)/2
        q=rng.normal(size=(n,3))
        p=q*((v-u)/2/np.linalg.norm(q,axis=1))[:,None]
        h=rise(32*v-30)*rise(64*(1-v))*rise(2-16*u)
        i=np.flatnonzero(h>0)
        from scipy.spatial.distance import cdist
        N=((t[i,None]-t)>cdist(p[i],p)).sum(1)
        X=4/np.sqrt(6)*eps/ks**2*(table[:,N]@h[i])
        arr.append(X)
        print(R,j,n,len(i),*['%.10g'%x for x in X],file=file)
    for k,B in zip(ks,np.array(arr).T):
        d=np.std(B[boot.integers(256,size=(2000,256))],axis=1,ddof=1)
        print(R,'k mean SD boot95 q025 q50 q975 zeros',*['%.7g'%x for x in [k,B.mean(),B.std(ddof=1),*np.quantile(d,[.025,.975]),*np.quantile(B,[.025,.5,.975]),sum(B==0)]])
