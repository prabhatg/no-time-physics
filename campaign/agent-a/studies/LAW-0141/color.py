"""Half-trace generator tests. Integer matrices in signed weight basis."""
from itertools import product,permutations
import numpy as np
for n in (1,2,3,4,8):
    dim=2*(n+1)
    def E(i,j):
        M=np.zeros((dim,dim),dtype=int)
        M[i-1 if i>0 else i,j-1 if j>0 else j]=1
        return M
    def X(i,j,p):return E(i,j)+p*np.sign(i*j)*E(-j,-i)
    def bracket(a,b):return a@b-b@a
    def norm(a):return np.sum(a*a)//2
    def same(a,b):assert np.array_equal(a,b)
    def H(i,p):return E(i,i)+p*E(-i,-i)
    others=list(range(2,n+2))
    signs=(-1,1)
    A=H(1,-1);Y=H(1,1)
    count=[0,0,0]
    for j in others:
        for i,k in ((1,j),(j,1)):
            for si,sk,p,q in product(signs,repeat=4):
                a,b=i*si,k*sk
                u=X(a,b,p)
                assert norm(u)==1
                same(bracket(A,u),(A[a-1 if a>0 else a,a-1 if a>0 else a]-A[b-1 if b>0 else b,b-1 if b>0 else b])*u)
                same(bracket(Y,u),(1 if i==1 else -1)*X(a,b,-p))
                ca=bracket(u,X(b,a,q))
                same(ca,H(a,-p*q)-H(b,-p*q))
                assert norm(ca)==2
                lo=bracket(u,X(b,-a,q))
                same(lo,(1+p*q)*E(a,-a))
                assert norm(lo)==1+p*q
                count[i==1]+=int(norm(lo)>0)
    for j,k in permutations(others,2):
        for i1,j1,k1,p,q in product(signs,repeat=5):
            a,b,c=i1,j1*j,k1*k
            same(bracket(X(a,b,p),X(b,c,q)),X(a,c,-p*q))
            count[2]+=1
    # Jacobi redistribution, including long, Cartan and image terms.
    roots=[X(1,j*s,p) for j in others for s,p in product(signs,repeat=2)]+[2*E(1,-1)]
    for a,b in product(roots,repeat=2):
        lhs=np.trace(bracket(a,a.T)@bracket(b,b.T))
        assert lhs==np.sum(bracket(a,b.T)**2)-np.sum(bracket(a,b)**2)
    generators=[X(i,j*s,-1) for j in others for s in signs for i in [1]]
    generators+=list(map(np.transpose,generators))
    flavor=4*sum(np.trace(u@u.T) for u in generators)//2
    assert flavor==16*n
    print('N, stack/probe long tests with nonzero bracket, distinct tests, flavor weight, Jacobi checks',n,*count,flavor,len(roots)**2)
