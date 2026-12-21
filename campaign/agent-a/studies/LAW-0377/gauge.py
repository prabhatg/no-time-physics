"""Finite cochain counts. Incidences exact. U(1) face integrals in Arb."""
from itertools import combinations
from sympy import Matrix, zeros, diag, eye, Rational as Q, prod
from flint import arb as R,ctx
ctx.prec=256
def pdet(M):
    # lowest nonzero coefficient of det(tI-M)
    return abs(next(x for x in reversed(M.charpoly().all_coeffs()) if x))
def counts(n,edges,loops,roots):
    E=len(edges)
    D=zeros(E,n)
    for l,(i,j) in enumerate(edges):
        D[l,i]=-1
        D[l,j]=1
    F=zeros(len(loops),E)
    for l,(p,q) in enumerate(loops):
        for s,walk in [(1,p),(-1,q)]:
            for edge in zip(walk,walk[1:]):
                F[l,edges.index(edge)]+=s
    assert F*D==zeros(F.rows,n)
    r=D.rank()
    assert r==n-len(roots)
    d0=D.T*D
    d1=D*D.T+F.T*F
    Dr=D[:,[i for i in range(n) if i not in roots]]
    tree=(Dr.T*Dr).det()
    k=F.rank()
    h=E-r-k
    assert h>=0 and d1.rank()==r+k
    assert pdet(d1)==pdet(d0)*pdet(F.T*F)
    # Gaussian gauge coefficient z multiplies DDᵀ in edge block
    for z in (Q(1,3),Q(1),Q(7)):
        assert pdet(z*D*D.T+F.T*F)==z**r*pdet(d1)
    print('V E F rankD rankF harmonic redundant tree pdet0 pdetT',n,E,F.rows,r,k,h,F.rows-k,tree,pdet(d0),pdet(F.T*F))
    return tree,pdet(d0),pdet(F.T*F),k,h
def layer(m):
    edges=[(0,i) for i in range(1,m+1)]+[(i,m+1) for i in range(1,m+1)]
    loops=[((0,i,m+1),(0,j,m+1)) for i,j in combinations(range(1,m+1),2)]
    return edges,loops
for m in (2,3,4,5,8):
    edges,loops=layer(m)
    tree,g,t,k,h=counts(m+2,edges,loops,[0])
    assert tree==m*2**(m-1) and g==(m+2)*tree and t==(2*m)**(m-1) and k==m-1 and h==0
    # tree gauge leaves m-1 non-root path phases
    assert (m*eye(m-1)-Matrix.ones(m-1)).det()==t/tree==m**(m-2)
    if m>2:
        assert counts(m+2,edges,[],[0])[-2:]==(0,m-1)
pentagon=[(0,1),(1,4),(0,2),(2,3),(3,4)]
assert counts(5,pentagon,[],[0])==(5,25,1,0,1)
assert counts(5,pentagon,[((0,1,4),(0,2,3,4))],[0])==(5,25,5,1,0)
edges,loops=layer(2)
assert counts(6,edges,loops,[0,4,5])==(4,16,4,1,0)
# Compact U(1) single face. Z=e^{-beta}I0(beta), positive series and tail bound.
for beta in (1,100):
    b=R(beta)
    S=term=R(1)
    for k in range(1,241):
        term*=b*b/(4*k*k)
        S+=term
    q=b*b/(4*241**2)
    cert=(S+R(0,term*q/(1-q)))*(-b).exp()
    exact=b.bessel_i(0)*(-b).exp()
    assert cert.overlaps(exact)
    close=exact*(2*R.pi()*b).sqrt()
    print('beta compact Z and Z/Gaussian',beta,exact.str(12),close.str(12))
for q in (Q(1,2),Q(1),Q(3,2)):
    w=-2-2*q
    odds=(R(12)/5)**(R(int(2*q)-2)/2)
    print('exponent weight conformal45 conformal48 odds relative to baseline',q,w,45+12*w,48+12*w,odds.str(12))
# Exploratory order-of-projection failure for the four-edge diamond.
D=Matrix([[-1,1,0,0],[-1,0,1,0],[0,-1,0,1],[0,0,-1,1]])
u=Matrix([1,-1,1,-1])/2
P=u*u.T
T=zeros(4,4)
T[0,2]=T[1,3]=1
X=T-T.T
assert P*D==zeros(4,4) and P*P==P and P.rank()==1
assert X*X==-eye(4) and P*X*P==zeros(4,4) and P*T*P==P/2
assert X*D != zeros(4,4)
print('projected commutator rank', (P*X*P).rank(),'versus projected SJ covariance trace',P.trace()/2)
