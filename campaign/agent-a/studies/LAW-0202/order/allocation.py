from masks import thermal,gate,geometry,get
from scipy.sparse.csgraph import maximum_bipartite_matching
from scipy.sparse import csr_matrix
import numpy as np
from functools import lru_cache
thermal=lru_cache(None)(thermal)

def sets(d,n):
    p,_=get(d,n,0)
    scale=10**7
    t,x,*z=(np.rint(p*scale).astype(np.int64)).T
    t-=scale;x+=3*scale//4
    f=(x>4*np.abs(t))
    for q in z:f&=(np.abs(q)<scale//4)
    q=x*x-t*t
    return geometry(d,n)+[set(np.flatnonzero(f & (q>(l*scale//8)**2) & (q<(h*scale//8)**2))) for l,h in [(2,6),(6,10)]]
def oracle(d,n,G):
    def lo(i):
        # minimum geometric numerator under 10% gate
        x=next(j for j in range(1,n+1) if j*10**d>=9**d*2**(d//2)*i)
        assert gate(x,i,d)==1
        return x
    m=lo(1)
    req=[lo(m),m,1,1,1]
    for mask in range(1,32):
        sub=[i for i in range(5) if (mask>>i)&1]
        avail=len(set().union(*(G[i] for i in sub)))
        need=sum(req[i] for i in sub)
        if avail<need:
            return ('cut',mask,avail,need)
    # stronger feasible case: require an exact 1:2 bath pair.
    req[-1]=2
    bins=[];targets=[]
    for i in range(4):
        slots=[[i]] if i<3 else [[3],[4]]
        num=0
        for (k,) in slots:
            bins.extend([G[k]]*req[k])
            targets.extend([i]*req[k]);num+=req[k]
        bins.extend([set(range(n)).difference(*(G[k] for (k,) in slots))]*(n//4-num))
        targets.extend([i]*(n//4-num))
    ok=np.zeros((n,n),np.int8)
    for j,b in enumerate(bins):ok[j,list(b)]=1
    assignment=maximum_bipartite_matching(csr_matrix(ok),perm_type='column')
    assert sorted(assignment)==list(range(n)) and all(ok[i,a] for i,a in enumerate(assignment))
    chosen=np.zeros(n,np.int16)
    chosen[assignment]=targets
    assert all(sum(chosen==i)==n//4 for i in range(4))
    assert counts(chosen,G)==req
    assert min(thermal(*req[-2:])[3:])==1
    return ('witness',*req)

def counts(role,G):
    return [sum(int(role[i])==j for i in g) for j,g in zip([0,1,2,3,3],G)]
def compare(role,G,d):
    s,m,e,n,f=counts(role,G)
    t=gate(s,m,d);r=gate(m,e,d)
    h=min(thermal(n,f)[3:])
    return [int(u==1) for u in [t,r,min(t,r),h,min(t,r,h)]]
if __name__=='__main__':
 for d in [2,4]:
    for n in [128,256,512,1024]:
        s,b,c,e,i,j=sets(d,n)
        for rev,b1 in enumerate([b,c]):
            G=[s,b1,e,i,j]
            check=np.random.default_rng([202,d,n]).permutation(n)%4
            indices=[x.split() for x in open('masks.log') if x.startswith(f'{d} {n} ')][0]
            assert counts(check,G)==[int(indices[k]) for k in [2,3+rev,5,6,7]]
            scores=np.array([compare(np.random.default_rng([202,d,n,s]).permutation(n)%4,G,d) for s in range(1,1025)])
            print(d,n,rev,*oracle(d,n,G),'scores',*scores.sum(0),flush=True)
