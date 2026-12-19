from itertools import permutations
from collections import Counter
from fractions import Fraction as F
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
def graph(p):
    # In increasing u, covers from i are new record lows among future v>v_i.
    n=len(p)
    v=np.r_[0,np.asarray(p)+1,np.max(p,initial=0)+2]
    z=np.where(v[None,:]>v[:,None],v[None,:],np.inf)
    z[np.tril_indices(len(v))]=np.inf
    i,j=np.where(z[:,1:]<np.minimum.accumulate(z,axis=1)[:,:-1])
    return i,j+1
def width(p,details=False):
    i,j=graph(p);n=len(p)+2
    # A directed closure cut. Positive node weight rewards inclusion.
    b=np.bincount(i,minlength=n)-np.bincount(j,minlength=n)
    u=np.where(b>0)[0];v=np.where(b<0)[0]
    cap=csr_matrix((np.r_[np.full(len(i),1+len(i)),b[u],-b[v]],
        (np.r_[j,np.full(len(u),n),v],np.r_[i,u,np.full(len(v),n+1)])),shape=(n+2,n+2))
    flow=maximum_flow(cap,n,n+1)
    w=int(b[u].sum()-flow.flow_value)
    # Flow down reversed edges compensates degree imbalance except at
    # unsaturated vertices. The min-cut formula alone suffices here.
    if details:return w,int(((i<=len(p)//2)&(j>len(p)//2)).sum()),len(i)
    return w
if __name__=='__main__':
    from independent import permgraph
    hist=Counter();changed=[];one=[]
    for p in permutations(range(1,7)):
        w,uniform,sym=permgraph(p)
        assert width(p)==w
        hist[w]+=1
        if sym!=w:changed.append((''.join(map(str,p)),w,sym))
        if uniform:one.append(p)
    print(sorted(hist.items()),'uniform',len(one),'symmetric penalties',changed)
    assert len(one)==38 and len(changed)==2
    for n in range(2,10,2):
        cuts=[width(p,True)[1] for p in permutations(range(1,n+1))]
        H=lambda n:sum(F(1,i) for i in range(1,n+1))
        m=n//2
        expected=(n+3)*H(n)-(n+4)*H(m)
        assert F(sum(cuts),len(cuts))==expected
        print(n,expected)
