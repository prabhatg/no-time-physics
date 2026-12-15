"""Independent graph checks and a port calibration with integer enclosures."""
from shared import get
from fractions import Fraction as F
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
import numpy as np,csv,sys
rows=list(csv.DictReader(open(sys.argv[1])))
for n in (128,256,512,1024):
    X=np.rint(get(4,n,0)[0]*10**7).astype('int64')
    d=X[:,0]-X[:,0,None]
    R=(d>0)&(d**2>sum((z-z[:,None])**2 for z in X.T[1:]))
    Z=csr_matrix(R,dtype=np.int32)
    C=R&((Z@Z).toarray()==0)
    isolated=~(C.any(0)|C.any(1))
    assert isolated.any()
    def rank(R,C):
        return np.array([np.count_nonzero(C[np.ix_(l,l)])-len(l)+1 for i in range(n) for l in [np.r_[np.where(R[:,i])[0],i]]])
    p,q=rank(R,C),rank(R.T,C.T)
    want={(i,j):(p[i],q[j]) for i,j in zip(*np.where(C)) if p[i]>0 and q[j]>0}
    have={(int(r['u']),int(r['v'])):(int(r['before']),int(r['after'])) for r in rows if int(r['N'])==n}
    assert want==have
    print(n,'isolated',isolated.sum(),'components',connected_components(Z,directed=False,return_labels=False),'ports',len(have))
def b(i,j):
    row,=[r for r in rows if int(r['N'])==1024 and (int(r['u']),int(r['v']))==(i,j)]
    return sorted(abs(int(row[k])) for k in ('lower1e4','upper1e4'))
a,b1,c,d1=b(108,478),b(108,729),b(119,478),b(119,729)
lo=F(a[0]*d1[0],b1[1]*c[1]);hi=F(a[1]*d1[1],b1[0]*c[0])
print('absolute cross ratio enclosed',lo,hi,float(lo),float(hi))
assert F(526,100)<lo and hi<F(536,100)
assert all(int(d['lower1e4'])*int(d['upper1e4'])>0 for d in rows)
seen=set()
for i,a,b,j in [(10,62,69,108),(1,15,26,119),(478,886,895,1021),(729,942,972,1022)]:
    assert seen.isdisjoint((i,a,b,j))
    seen.update((i,a,b,j))
    div=np.zeros(n,dtype=int)
    for u,v,h in [(i,a,1),(a,j,1),(i,b,-1),(b,j,-1)]:
        assert C[u,v]
        div[u]-=h
        div[v]+=h
    assert not div.any() and not R[a,b] and not R[b,a]
assert all(C[u,v] for u in (108,119) for v in (478,729))
print('four disjoint conserved circuits and four causal transfers')
