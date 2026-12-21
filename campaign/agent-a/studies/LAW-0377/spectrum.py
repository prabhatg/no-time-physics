"""Inverse SJ test. Full integer ranks, followed by Arb uncertainty propagation."""
from flint import fmpz_mat as M, arb_mat as A, arb as R, acb_mat as H, acb, ctx
from itertools import combinations
from collections import Counter
ctx.prec=256
def skew(X):return X-X.transpose()
def comm(B,X):return B*X-X*B
def basis(C,L,kind):
    n=C.nrows()
    for i,j in combinations(range(n),2):
        if C[i,j]!=0 and (kind=='free' or L[i,j]==0):
            X=type(C)(n,n)
            X[i,j]=1
            X[j,i]=-1
            yield X
def orders(n):
    pairs=list(combinations(range(n),2))
    for bits in range(2**len(pairs)):
        C=M(n,n)
        for k,(i,j) in enumerate(pairs):
            if bits&(1<<k):C[i,j]=1
        P=C*C
        if any(p and not c for p,c in zip(P.entries(),C.entries())):continue
        L=M(n,n)
        for i,j in pairs:
            if C[i,j] and not P[i,j]: L[i,j]=1
        yield C,L
def powers(T):
    U=T
    while not U.is_zero():
        yield U
        U=U*T
def leading_minor(T,mats):
    # Exploratory check of the general proof after the census.
    m=len(mats)
    n=T.nrows()
    chain=[next(i for i in range(n) if any(mats[-1][i,j] for j in range(n)))]
    for k in range(m-1):
        chain.append(next(j for j in range(n) if T[chain[-1],j] and
                          any(mats[m-k-2][j,h] for h in range(n))))
    X=skew(mats[-1])
    Q=X*X.transpose()
    for k,U in enumerate(mats[:-1]):
        Y=comm(Q,skew(U))
        assert Y[chain[0],chain[k+1]]>0
        assert all(Y[chain[0],j]==0 for j in chain[1:k+1])
def census(n):
    stats=Counter()
    for C,L in orders(n):
        stats['all']+=1
        if (C*C).is_zero():
            stats['no_nonlink']+=1
            continue
        if C[0,n-1] and not L[0,n-1]:stats['eligible']+=1
        for alg,T in [('C',C),('L',L)]:
            mats=list(powers(T))
            leading_minor(T,mats)
            # 7^(m-1) K, where m is the highest nonzero power.
            K=M(n,n)
            for j,U in enumerate(mats):K+=U*((-1)**j*7**(len(mats)-1-j))
            X=skew(K)
            B=X*X.transpose()
            for tag,cols in [('free',list(basis(C,L,'free'))),('equal',[skew(L)]+list(basis(C,L,'equal'))),('path',list(map(skew,mats)))]:
                Ranks=M([comm(B,Y).entries() for Y in cols])
                null=len(cols)-Ranks.rank()
                assert null>=1
                if null==1:
                    stats[alg+tag]+=1
                    if tag=='equal' and C[0,n-1] and not L[0,n-1]:stats[alg+'05']+=1
    print('n total trivial eligible C(free,equal,path,endpoint) L(same)',n,*[stats[key] for key in ['all','no_nonlink','eligible','Cfree','Cequal','Cpath','C05','Lfree','Lequal','Lpath','L05']])
    return stats
for n in range(1,7):
    t=census(n)
    if n==5: assert t['all']==357
    if n==6: assert t['all']==4824
def three(q):
    K=M(6,6)
    for i in (0,1,2,3):
        for j in (0,1):K[i,2*(i//2+1)+j]=1
    for i in (0,1):
        for j in (0,1):K[i,j+4]=q if i==j else 3-q
    return K
X,Y=map(skew,[three(1),three(2)])
assert X!=Y and X*X==Y*Y
print('equal B, distinct K05',X[0,5],Y[0,5])
def active(T,u):
    X=K=T
    for j in range(2,6):
        X=(X*T)*u
        K=K+X
    return K
def diag(xs):
    D=H(6,6)
    for i,x in enumerate(xs):D[i,i]=x
    return D
def passive(K):
    X=H(skew(K))*acb(0,1)
    vals,l,r=X.eig(left=True,right=True,algorithm='rump')
    assert all(v.imag.contains(0) and (v.real>0 or v.real<0) for v in vals)
    S=(r*diag([abs(v.real) for v in vals])*l).real
    assert all(p.overlaps(q) and abs(p-q)<R('1e-50') for p,q in zip((S*S).entries(),(X*X).real.entries()))
    return S
def norm(X):return sum(v.abs_upper()**2 for v in X.entries()).sqrt()
def invert(S,C,L,e):
    B=S*S
    U=skew(L)
    cols=list(basis(C,L,'equal'))
    F=A([comm(B,V).entries() for V in cols]).transpose()
    G=(F.transpose()*F).inv()
    fac=sum(G[i,i] for i in range(G.nrows())).sqrt()
    c=G*F.transpose()*A([comm(B,U).entries()]).transpose()*(-1)
    X=U
    for i,V in enumerate(cols):
        X=X+V*c[i,0]
    res=norm(comm(B,X))
    d=e*(2*norm(S)+e)
    den=1-R(2).sqrt()*2*fac*d
    if not den>0:return X,res,None
    return X,res,fac*(res+2*d*norm(X))/den
def toarb(Z):return A([[int(Z[i,j]) for j in range(6)] for i in range(6)])
L=M(6,6)
for i,j in [(0,1),(0,2),(1,3),(2,3),(2,4),(3,5),(4,5)]:L[i,j]=1
Z=L+L*L+L*L*L
C=M([[int(bool(Z[i,j])) for j in range(6)] for i in range(6)])
L,C=toarb(L),toarb(C)
for D,T,u in [(2,C,-R(1)/32),(4,L,-1/(8*R.pi()*R(6).sqrt()))]:
    K=active(T,u)
    S=passive(K)
    I=toarb(M([[int(i==j) for j in range(6)] for i in range(6)]))
    for tag,gain,common,single in [('clean',1,0,0),('amplified',3,0,0),('white',1,R('0.01'),0),('local',1,0,R('0.0001'))]:
        Shat=S*gain+I*common
        Shat[0,0]+=single
        P,res,bound=invert(Shat,C,L,R(single))
        err=abs(P[0,5]-K[0,5])
        if single==0:
            assert res<R('1e-48') and norm(P-skew(K))<R('1e-48')
        else:
            assert err>0 and (bound is None or err<bound)
        show=lambda x:'inconclusive' if x is None else x.str(10)
        print('D, type, ratio, truth, error, residual, bound',D,tag,*map(show,[P[0,5],K[0,5],err,res,bound]))
# Exploratory, distinguishes even unordered nonlink multisets.
def twins(switch):
    K=M(7,7)
    v=[1,1,-2]
    for i in range(3):
        K[i,3]=K[3,i+4]=3
        for j in range(3):
            K[i,j+4]=3+3*(i==j)-switch*v[i]*v[j]
    return K
X,Y=map(skew,[twins(0),twins(1)])
assert X*X==Y*Y and sorted(X.entries())!=sorted(Y.entries())
print('seven-event equal B, distinct threefold nonlink weights',
      sorted(set(int(x) for x in X.entries() if x>0 and x!=3)),
      sorted(set(int(x) for x in Y.entries() if x>0 and x!=3)))
