"""Finite-field squarefreeness for the uncoupled chains. Post-score checks."""
from flint import nmod_mat, nmod_poly
import numpy as np
from sympy import isprime
from chains import setup, abelian
from response import spectrum,cell
p,r=10000079,244664
assert isprime(p) and r*r%p==2
def inv(x): return pow(int(x),-1,p)
def mat(X):
    assert np.all(X==np.rint(X))
    return nmod_mat(np.asarray(X,dtype=int).tolist(),p)
def eye(n): return mat(np.eye(n,dtype=int))

def coefficients(color):
    # Extract dimensionless integer hopping adjacency and 16x electric sums.
    # At n=6, T = -3/sqrt(2) times the signed adjacency, V = sqrt(2)/192 times W.
    build=setup if color else abelian
    # Use spacing 1/2 only for coefficient extraction. All operations
    # in the chain builder then use exactly representable small dyadics.
    T,V,C,N=build(6,np.ones(5),unit=True)
    def integer(X):
        assert np.all(X==np.rint(X))
        return np.rint(X).astype(np.int64)
    A=integer(-T.toarray())
    W=integer(V.toarray()*64)
    t0,v0,_,_=build(6,np.ones(5))
    assert np.max(abs(t0.toarray()+A*(3/np.sqrt(2))))<1e-12
    assert np.max(abs(v0.toarray()-W*np.sqrt(2)/192))<1e-12
    M=np.diag(N@((-1)**np.arange(6)))
    assert np.max(abs(A))==1
    if color:
        # Total Casimir is integer in this sector. Verify annihilator
        # and commutation over Z, prior to any reduction.
        c=integer(C.toarray())
        I=np.eye(len(A),dtype=np.int64)
        assert max(np.abs(c).sum(1))<100
        D=(2*I-c)@(6*I-c)@(12*I-c)
        assert not (c@D).any() and np.trace(D)==144*175
        for B in (A,W,M): assert not (B@c-c@B).any()
        P=mat(D)*inv(144)
        assert P.rank()==175
    else:
        P=eye(20)
    return (P*mat(A)*((-3*inv(r))%p),P*mat(W)*((r*inv(192))%p),
            P*mat(M)*((3*inv(4))%p if color else 1))

def poly(block,L,discard):
    T,V,M=block
    f=(T*inv(L)+V*L+M).charpoly()
    g=f.right_shift(discard)
    assert g.left_shift(discard)==f
    return g

def product(f,g):
    # Power sums of roots from -t d log det(1-tH)/dt.
    # The exponential generating functions multiply for a Kronecker sum.
    n=f.degree()*g.degree()
    assert n<p and n*p*p<2**63
    factorial=[1]
    for i in range(1,n+1): factorial.append(factorial[-1]*i%p)
    def egf(h):
        d=h.degree()
        a=h.reverse()
        assert a[0]==1 and a.degree()==d
        b=(-a.derivative()).mul_low(a.inverse_series_trunc(n),n)
        return nmod_poly([d]+[int(b[i-1])*inv(factorial[i])%p for i in range(1,n+1)],p)
    u=egf(f).mul_low(egf(g),n+1)
    power=np.array([int(u[i])*factorial[i]%p for i in range(n+1)],dtype=np.int64)
    assert power[0]==n
    # Newton identities for characteristic coefficients. Dot products fit int64.
    coef=np.zeros(n+1,dtype=np.int64)
    coef[0]=1
    for i in range(1,n+1):
        coef[i]=(-int(power[1:i+1]@coef[i-1::-1])%p)*inv(i)%p
    return nmod_poly(coef[::-1].tolist(),p)

def check(f,g,simple):
    h=product(f,g)
    d=h.gcd(h.derivative()).degree()
    print('degree gcd-degree',h.degree(),d)
    assert (d==0)==simple
U,S=map(coefficients,[False,True])
for m in (999,1000,1001):
    L=m*inv(1000)%p
    f,g=poly(U,L,0),poly(S,L,225)
    assert (f.degree(),g.degree())==(20,175)
    print('length numerator',m)
    check(f,g,True)
    if m==1000:
        print('identical chains control')
        check(f,f,False)
    x,y=[spectrum(cell(j,6,b),m/1000) for j,b in enumerate((1,.75))]
    print('numerical minimum gap %.7g'%np.diff(np.sort(np.add.outer(x,y).ravel())).min())
a,w=np.loadtxt('posterior.dat').T
for k in (0,1):
    v=w*a**k
    v/=v.sum()
    print('prior power',k,'A95',np.interp(.95,np.cumsum(v)-v/2,a))
grid=np.loadtxt('contact.dat')
row,=grid[(grid[:,4]>0)&(grid[:,5]>0)&(grid[:,-1]<0)]
assert row[-1]+.006>0
print('switched support K',row[-1]+.006)
