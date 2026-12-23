"""Finite witnesses. Vertices of A have no positions in the energy law."""
import numpy as np
from scipy.linalg import hadamard
from scipy.sparse import csr_matrix,bmat,eye,kron
from scipy.sparse.csgraph import connected_components, shortest_path
def bip(B):
    h=bmat([[None,B],[B.T,None]],format='csr',dtype=np.int64)
    h.eliminate_zeros()
    assert np.all(abs(h.data)==1)
    assert (h@h-16*eye(h.shape[0])).nnz==0
    return h
def cells(n):
    assert n%32==0
    return bip(kron(eye(n//32),hadamard(16)))
def torus(dim,L):
    n=L**dim
    v=np.eye(dim,dtype=int)[np.arange(3)%dim]*np.array([2**(i//dim) for i in range(3)])[:,None]
    h=kron(eye(n,dtype=int),hadamard(2),format='csr')
    B=h
    for shift in v:
        idx=np.arange(2*n)
        q=np.array(np.unravel_index(np.arange(n),(L,)*dim)).T
        j=np.ravel_multi_index(((q+shift)%L).T,(L,)*dim)
        idx[1::2]=2*j+1
        B=B[:,idx]@h
    return bip(B)
def lift(L,seed):
    rng=np.random.default_rng(seed)
    n=16*L
    v=np.arange(n).reshape(16,L)
    B=eye(n,dtype=int,format='csr')
    ps=[]
    for b in [1,2,4,8]:
        perm=[]
        rows=[];cols=[];data=[]
        for x in range(16):
            if x&b:continue
            p=rng.permutation(L)
            perm.append(p)
            i=v[x];j=v[x^b,p]
            rows.extend([i,i,j,j]);cols.extend([i,j,i,j])
            data.extend([np.ones(L)]*3+[-np.ones(L)])
        ps.append(perm)
        B=B@csr_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n),dtype=np.int64)
    out=np.array([rng.permutation(L) for _ in range(16)])
    perm=(out+L*np.arange(16)[:,None]).flatten()
    B=B[:,np.argsort(perm)].tocsr()
    for x in range(16):
        assert np.all(np.abs(B[v[x],v[x,out[x]]])==1)
    for step,b in enumerate([1,2,4,8]):
        for p,x in zip(ps[step],[j for j in range(16) if not j&b]):
            assert np.all(np.abs(B[v[x],v[x^b,out[x^b,p]]])==1)
    return bip(B)
if __name__=='__main__':
    for name,H in [('cells',cells(2048)),('line',torus(1,512)),('plane',torus(2,24)),('space',torus(3,8)),('lift',lift(64,429))]:
        n=H.shape[0]
        c=connected_components(H,directed=False)[0]
        r=shortest_path(abs(H),directed=False,indices=0,unweighted=True)
        print(name,'N',n,'components',c,'ball sizes',*[int((r<=k).sum()) for k in range(1,7)])
        assert (c==1)==(name!='cells')
    for dim,L in [(1,240),(2,36),(3,16)]:
        H=torus(dim,L)
        r=shortest_path(abs(H),directed=False,indices=0,unweighted=True)
        print('growth',dim,'ball sizes',*[int((r<=k).sum()) for k in (2,4,6,8,10,12)])
