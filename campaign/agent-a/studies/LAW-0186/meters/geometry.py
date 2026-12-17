"""Calibrated evaluator and a neutral correlation-only decoder."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from collections import defaultdict

def recover(N):
    # A controlled single Gaussian channel. No labels passed to decoder.
    W=np.linalg.inv(np.sqrt(N))
    np.fill_diagonal(W,0)
    ids=np.argsort(W,axis=1)
    n=len(N);k=np.arange(n)
    gap=min(W[k,ids[:,8]]-W[k,ids[:,7]])
    assert gap>1e-10
    adj=[set(r[:8]) for r in ids]
    edges=[(i,j) for i in range(n) for j in adj[i] if i<j]
    assert len(edges)==4*n
    I={e:k for k,e in enumerate(edges)}
    root=np.arange(len(edges))
    def find(a):
        while root[a]!=a:
            root[a]=root[root[a]]
            a=root[a]
        return a
    def merge(i,j,u,v):
        a=find(I[min(i,j),max(i,j)]);b=find(I[min(u,v),max(u,v)])
        root[a]=b
    for i,j in edges:
        for u in adj[i]-{j}:
            opposite=(adj[j]&adj[u])-{i}
            if not opposite:merge(i,j,i,u)
            else:
                v,=opposite
                merge(i,j,u,v)
    groups=defaultdict(list)
    for t,e in enumerate(edges):groups[find(t)].append(e)
    assert len(groups)==4
    xx=np.zeros((n,n),int)
    # Removing one color decomposes into parallel layers. Quotient into a cycle.
    for parallel in groups.values():
        mat=np.zeros((n,n),int)
        a,b=np.array(list(set(edges)-set(parallel))).T
        mat[a,b]=1
        m,S=connected_components(csr_matrix(mat),directed=False)
        dist=np.full((m,m),m)
        np.fill_diagonal(dist,0)
        a,b=np.array(parallel).T
        dist[S[a],S[b]]=dist[S[b],S[a]]=1
        for i in range(m):dist=np.minimum(dist,dist[:,i,None]+dist[i,:])
        xx+=dist[S[:,None],S[None,:]]**2
    return set(edges),xx,gap

def normalized(G):return (G**2)/G.diagonal()[:,None]/G.diagonal()[None,:]
L=5
rng=np.random.default_rng(186)
X=np.indices((L,)*4).reshape(4,-1).T[rng.permutation(L**4)]
S=(X[:,None,:]-X[None,:,:])%L
D=(np.minimum(S,L-S)**2).sum(2)
adj=set(zip(*np.where(np.triu(D==1))))
x=4*np.sin(np.pi*np.indices((L,)*4)/L)**2
for name,d in [('nearest',x.sum(0)),('improved',6*(1-(1-x/6).prod(0)))]:
    G=np.fft.ifftn(1/(.1**2+.25*d)).real[tuple(S.transpose(2,0,1))]
    assert G.min()>0
    H=normalized(G)
    e,q,g=recover(H)
    assert adj==e and np.array_equal(q,D)
    f=np.where((X.sum(1)%2)==0,2.,1.)
    W=f[:,None]*G*f[None,:]
    assert np.allclose(H,normalized(W),atol=1e-13)
    print(name,len(e),'edges',np.count_nonzero(q==D),'ordered pairs','gap %.9g local covariance range %.9g'%(g,np.ptp(W.diagonal())))
    # Blind implementation could mistake dormant shear for length metric.
    for v in [1,-1]:
        i,j=np.where((X==0).all(1))[0][0],np.where((X==np.array([1,v%L,0,0])).all(1))[0][0]
        print('diagonal',v,'graph squared',q[i,j],'shear squared',2+v,'intensity %.12g'%H[i,j])
