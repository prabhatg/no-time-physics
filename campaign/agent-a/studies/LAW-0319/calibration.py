import numpy as np
from staggered import graph
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh
def run(n,c,q):
    a=8/n
    T,L,M=graph(n,q,c)
    base=-T*(.5/a)+diags(.5*a*np.sum((L+q)**2,axis=1))
    def energy(r):
        h=base+diags((.02+r*a/8)*M)
        z,v=eigsh(h,k=1,v0=np.ones(len(L)),which='SA',tol=1e-11)
        assert np.linalg.norm(h@v-z*v)<1e-7
        return z[0]/8
    return np.array([energy(r) for r in (-1,0,1)])
for n,c in [(12,2),(12,3),(14,2),(16,2)]:
    f=run(n,c,0)
    for q in (.25,.5):
        print('n cutoff q minus zero plus',n,c,q,*['%.10f'%v for v in run(n,c,q)-f])
