"""Unsigned control, degree 6. Q=5 prime projective plane vs cubic torus and small cells."""
from itertools import product
import numpy as np
from scipy.linalg import block_diag
q=5
v=np.array([x for x in product(range(q),repeat=3) if any(x) and next(e for e in x if e)==1])
B=((v@v.T)%q==0).astype(int)
assert B.shape==(31,31)
assert np.array_equal(B@B.T,5*np.eye(31)+np.ones((31,31)))
plane=np.block([[np.zeros_like(B),B],[B.T,np.zeros_like(B)]])
n=6
c=np.zeros((n**3,n**3))
for x in product(range(n),repeat=3):
    i=np.ravel_multi_index(x,(n,)*3)
    for w in np.eye(3,dtype=int):
        for s in [-1,1]:
            j=np.ravel_multi_index((x+s*w)%n,(n,)*3)
            c[i,j]=1
for name,A in [('PG2_5',plane),('cubic',c),('K66',np.kron([[0,1],[1,0]],np.ones((6,6))))]:
    assert np.all(A.sum(axis=0)==6)
    l=np.linalg.eigvalsh(A)
    assert np.isclose((l**2).mean(),6)
    th=(6+30*np.sqrt(5))/31
    assert abs(l).mean()<=th+1e-12
    if name=='PG2_5':assert np.isclose(abs(l).mean(),th)
    print(name,'mean_abs %.10f fourth %.7f mean_free_gain_beta1 %.10f'%(abs(l).mean(),(l**4).mean(),np.logaddexp(-l/2,l/2).mean()))
