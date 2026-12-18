"""Full Fock calculation on four frozen spatial modes per flavor.
Orbitals in each flavor are A1 B1 A2 B2. No replacement by a self-energy.
"""
from itertools import combinations_with_replacement
from collections import defaultdict
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
from flint import arb as A,ctx
ctx.prec=180
# Uniform estimate, also valid for a single spin component right at a corner
M=4*A(13).sqrt()
for t in (2,4,6):
    for g in (10000,100000,1000000):
        e=A(t)/g*(1+10*M*(1+A(200).sqrt()))
        if e<1:
            a=1-e**2
            amp=((1-A(1)/t**2)*a).sqrt()-A(1)/t
            if amp>0: print('mobile t g profile interface lower',t,g,a.str(9),(amp**2).str(9))
sectors=defaultdict(list)
for state in range(65536):
    n=[(state>>(4*i)&15).bit_count() for i in range(4)]
    sectors[tuple(a-min(n) for a in n)].append(state)
reps=list(combinations_with_replacement(range(5),3))
keys=[(0,)+x for x in reps]
assert {tuple(sorted(k)) for k in sectors}==set(keys)
keys.append((1,0,0,0))
lookup={k:{s:i for i,s in enumerate(sectors[k])} for k in keys}
print('sectors representatives largest',len(sectors),len(reps),max(map(len,sectors.values())))
def term(s,inds):
    a=1
    for i in inds:
        if (s&((1<<i)-1)).bit_count()%2:a=-a
        s^=1<<i
    return s,a
def operators(k):
    row=[];col=[];co=[]
    for i,s in enumerate(sectors[k]):
        for j in range(16):
            if j%4!=3 and (s>>j)&3 in [1,2]:
                row.append(i);col.append(lookup[k][s^(3<<j)]);co.append(j%4==1)
        for j in (1,2,3):
            if (s>>j)&0x1111 in [0,0x1111]:
                h,sign=term(s,range(j,16,4))
                row.append(i);col.append(lookup[k][h]);co.append(sign*2)
    n=len(sectors[k])
    def mat(x):
        h=csr_matrix((x,(row,col)),shape=(n,n),dtype=float)
        h.eliminate_zeros()
        assert not (h-h.T).nnz
        return h
    co=np.array(co)
    return mat(co==0),mat(co==1),mat((co==2)*1-(co==-2)*1)
ops={k:operators(k) for k in keys}
zero=keys[0]
def matrix(k):
    a,b,c=ops[k];return t*a-b-g*c
rng=np.random.default_rng(306649)
def ground(k):
    h=matrix(k);n=h.shape[0]
    if n<10:return eigh(h.toarray(),subset_by_index=[0,0])[0][0]
    e,u=eigsh(h,k=1,which='SA',v0=rng.normal(size=n),tol=1e-13,ncv=42)
    assert np.linalg.norm(h@u-u*e)<1.e-8
    return e[0]
def window(k,add):
    h=matrix(k)
    e,u=eigh(h.toarray(),subset_by_value=(-np.inf,E+.101))
    assert len(e)==0 or np.linalg.norm(h@u-u*e)<1e-7
    d=e-E
    w=np.zeros((h.shape[0],2))
    for i,s in enumerate(sectors[zero]):
        for j in range(2):
            if bool(s>>j&1)!=add:
                y,a=term(s,[j]);w[lookup[k][y],j]=a*psi[i]
    a,b=(u.T@w).T**2
    assert np.max(abs(d*d*a-t*t*b),initial=0)<1.e-8
    return (w*w).sum(axis=0),np.array([[x[d<=z].sum() for x in (a,b)] for z in [.05,.1]])
print('t g E0 excited_sector_cost neutral_gap A05 B05 A10 B10')
for t in [2,4,6]:
    for g in [0,2,6,20,60,200]:
        h=matrix(zero)
        e,u=eigh(h.toarray(),subset_by_index=[0,1])
        E=e[0];psi=u[:,0]
        assert np.linalg.norm(h@psi-E*psi)<1.e-8
        cost=min(ground(k) for k in keys[1:-1])-E
        assert cost>1.e-9 and e[1]>E+1.e-9
        a,x=window((1,0,0,0),True)
        b,y=window((0,1,1,1),False)
        assert np.allclose(a+b,1,rtol=0,atol=1.e-10)
        print(t,g,*['%.7g'%z for z in (E,cost,e[1]-E,*(x+y).ravel())],flush=True)

