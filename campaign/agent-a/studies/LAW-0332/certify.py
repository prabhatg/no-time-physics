"""No opposite-parity resonance, proved by reduction. No float eigenspaces."""
from cells import raw,models,np
from flint import nmod_mat
from sympy import isprime
p=10000079
r=244664
assert isprime(p) and r*r%p==2
def inv(n):return pow(int(n),-1,p)
def mat(X):return nmod_mat(X.tolist(),p)
def arr(X):return np.array(X.tolist(),dtype=np.int64)
def eye(d):return np.eye(d,dtype=np.int64)
def single(color,n):
    A,W,M,O,C=raw(color,n)
    I=eye(len(A))
    # C has eigenvalues among 0,2,6. D/12 projects exactly.
    D=(2*I-C)@(6*I-C)
    assert not (C@D).any() and not (D@D-12*D).any()
    R,k=mat(D).rref()
    assert 12*k==np.trace(D)
    idx=[np.flatnonzero(z)[0] for z in arr(R)[:k]]
    P=mat(D[:,idx])
    back=mat(D[np.ix_(idx,idx)]).inv()
    def restrict(X):
        x=back*mat(X[idx,:])*P
        assert P*x==mat(X)*P
        return x
    H=restrict(A)*((n*inv(2*r))%p)+restrict(W)*((r*inv(32*n))%p)+restrict(M)*((3*inv(4))%p if color else 1)
    return arr(H),arr(restrict(O)*inv(2))
def sumop(X,Y):return (np.kron(X,eye(len(Y)))+np.kron(eye(len(X)),Y))%p
def blocks(key):
    H,O=single(*models[key][0])
    for s,n in models[key][1:]:
        h,o=single(s,n)
        H,O=sumop(H,h),sumop(O,o)
    d=len(H)
    B=sumop(H,H)
    V=np.kron(O,O)%p
    def char(X,sgn):
        # Basis e_i⊗e_j ± e_j⊗e_i, plus e_i⊗e_i in even sector.
        i,j=np.triu_indices(d,k=int(sgn<0))
        a=i*d+j
        b=j*d+i
        R=X[np.ix_(a,a)]+sgn*X[np.ix_(a,b)]*(a!=b)[None,:]
        return mat(R%p).charpoly()
    for u in (0,10,100,1000):
        X=B+(V*inv(u))%p if u else B
        f,h=[char(X,sgn) for sgn in (1,-1)]
        k=f.gcd(h).degree()
        print(key,'denominator (0 off)',u,'dimensions',f.degree(),h.degree(),'gcd degree',k)
        assert k==0 if u else k>0
for key in models: blocks(key)
