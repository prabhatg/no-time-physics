from sweep import *
from scipy.special import eval_laguerre,j0,i0
rng=np.random.default_rng(314666)
N=4096
for n in [.25,1,4,16]:
    for t in [2,4,8,16,32]:
        counts=rng.poisson(n*t*t/2,N)
        x=.5/n;target=j0(t)/2
        q=.5*eval_laguerre(counts,x)
        g=np.array([endpoint(ranks(rng.permutation(k)),x) for k in counts])
        for j in range(0,N,128):
            a=g[j:j+128];b=q[j:j+128]
            log('block',n,t,j,*[sum(s**p) for s in (a,b) for p in [1,2,3,4]],sum(a*b))
        for name,v in [('raw',g),('count',q),('difference',g-q)]:
            var=v.var(ddof=1)
            z=(v.mean()-(0 if name=='difference' else target))/(var/N)**.5
            log('summary',n,t,name,target,v.mean(),var,(var/N)**.5,z,max(abs(v)),np.mean((v-v.mean())**4)/var**2)
            assert np.isfinite(z)
        log('mean-variance test',n,t,np.mean((g-target)*(q-target)),np.mean((q-target)**2))
