"""Equal microscopic emission and 4-volume sampling scales."""
from bulk import D,raw_rule,clutter,chains,receipts,errors
from collections import Counter
import numpy as np
from scipy.stats import binomtest
rng=np.random.default_rng(367776)
r=32
M=320
assert M==1.25*D**3*r**4
diag=Counter()
good=np.zeros((2,5),dtype=int)
for _ in range(128):
    times,x=clutter(rng,M,0)
    a,b=chains(rng,r,0)
    t=np.r_[a,b,times]
    lab=np.repeat([0,1,2],[len(a),len(b),len(x)])
    pos=np.zeros((len(t),3))
    pos[len(a):len(a)+len(b),0]=D
    pos[len(a)+len(b):]=x
    order=t[None,:]-t[:,None]>=np.linalg.norm(pos[:,None]-pos[None,:],axis=-1)
    np.fill_diagonal(order,False)
    perm=rng.permutation(len(t))
    status,v,c,y=raw_rule(order[np.ix_(perm,perm)],8)
    diag[status]+=1
    exact=np.array_equal(np.sort(perm[v]),np.where(lab!=2)[0]) and c is not None
    if exact:
        assert np.array_equal(c==c[0],lab[perm[v]]==lab[perm[v[0]]])
        diag['recovered']+=1
    tag,rec=receipts([a,b])
    diag['tagged_'+tag]+=1
    if tag=='ok':
        z=errors(rec,0)
        if z is not None:
            passed=abs(z)<[.01,.03,.01,.01]
            good[1]+=np.r_[passed,passed.all()]
            if exact and status=='read':good[0]+=np.r_[passed,passed.all()]
print(sorted(diag.items()))
for label,row in zip(['order','tagged'],good):
    for name,n in zip(['ticks','time','radar','width','joint'],row):
        q=binomtest(n,128).proportion_ci(.99)
        print(label,name,n,128,'%.7f %.7f'%(q.low,q.high))
