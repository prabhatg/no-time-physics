"""Physical polarizations in a null frame. Exact variation, no fitted couplings.
Indices 0,1 are u,v. 2..4 are transverse. Units divide the correction by 4 alpha.
"""
import sympy as s
from itertools import permutations,product,combinations_with_replacement
from collections import defaultdict
rt=s.sqrt(3);I=s.eye
def st(A):return A-s.trace(A)*I(3)/3
def eps(i,j,k):return int(s.LeviCivita(i,j,k))
def dyad(i,j):
    E=s.zeros(3);E[i,j]=1
    return E
cyc=[(0,1,2),(1,2,0),(2,0,1)]
H=[dyad(i,j)+dyad(j,i) for k,i,j in cyc]+[s.diag(1,-1,0),s.diag(1,1,-2)/rt]
assert s.Matrix(5,5,lambda i,j:s.trace(H[i]*H[j])/2)==I(5)
def red(T):
    # Rows/columns A1 A2 A3 h23 h31 h12 diagonal1 diagonal2
    g=s.Matrix(5,5,lambda i,j:s.trace(H[i]*st(T*H[j]+H[j]*T))/2)
    X=s.Matrix(3,5,lambda k,p:-sum(eps(i,j,k)*T[i,r]*H[p][j,r]
                 for i,j,r in product(range(3),repeat=3))/rt)
    return T.row_join(X).col_join(X.T.row_join(g))
def lower(n,A):
    out=defaultdict(int)
    for i,j in product(range(3),repeat=2):
        for p,q,h in [(n,i+2,1),(i+2,n,-1)]:
            for u,v,r in [(n,j+2,1),(j+2,n,-1)]:
                if A[i,j]!=0:out[p,q,u,v]=h*r*A[i,j]
    return out
def raise_indices(T,start):
    out=defaultdict(int)
    for key,val in T.items():
        block=key[start:]
        out[key[:start]+tuple(1-i if i<=1 else i for i in block)]=val*(-1)**sum(i<=1 for i in block)
    return out
def gb(R,U):
    # Terms with Ricci of the unperturbed metric or leading probe vanish.
    K=raise_indices(U,1)
    D=s.zeros(5)
    for (i,j,k,l),a in R.items():
        for m in range(5):D[i,m]+=a*K.get((m,j,k,l),0)
    return 2*(D+D.T)
def cs(R,U):
    V=raise_indices(U,2)
    a=s.zeros(5,1)
    for (i,j,k,l),x in R.items():
        for p,q,m in permutations(range(5),3):
            if (p,q,k,l) in V:
                a[m]+=s.LeviCivita(i,j,p,q,m)*x*V[p,q,k,l]
    return a/(4*rt) # two cross terms and L coefficient 1/(2 sqrt3)
def direct(T):
    R=lower(0,T)
    assert gb(R,R)==s.zeros(5) and cs(R,R)==s.zeros(5,1)
    # C_abcd f^ab f^cd for f_vi = A'_i
    A=s.zeros(3)
    for (i,j,k,l),x in R.items():
        A[max(i,j)-2,max(k,l)-2]+=x*(1 if i==0 else -1)*(1 if k==0 else -1)/4
    M=s.zeros(8);M[:3,:3]=A
    for i,h in enumerate(H):
        U=lower(1,-h/2)
        M[:3,3+i]=cs(R,U)[2:,:]
        V=gb(R,U)[2:,2:]
        for j,g in enumerate(H):M[3+j,3+i]=-s.trace(g*V)/4
    M[3:,:3]=M[:3,3:].T
    return M
def eq(a,b):
    diff=(a-b).applyfunc(s.expand)
    assert diff==s.zeros(*a.shape),diff
if __name__=='__main__':
    z=s.symbols('t0:5')
    T=sum((p*h for p,h in zip(z,H)),s.zeros(3))
    M=direct(T)
    eq(M,red(T));eq(M,M.T)
    assert s.expand(s.trace(M))==0
    eq(M*M,2*s.trace(T*T)*I(8)/3)
    assert s.expand(s.trace(M[:3,3:]*M[3:,:3])-s.trace(T*T))==0
    print('arbitrary STF tensor via direct 5D contractions, reduced matrix and exact square: pass')
    G=[direct(h)*rt/2 for h in H]
    for i,j in combinations_with_replacement(range(5),2):
        eq(G[i]*G[j]+G[j]*G[i],2*int(i==j)*I(8))
    print('15 Clifford anticommutators passed')
    for T in [s.zeros(3),s.diag(1,1,-2),s.diag(1,2,-3),s.diag(1,-1,0)]:
        C=direct(T)
        print('tides',list(T.diagonal()),'spectrum',C.eigenvals())
        eq(C,red(T))
        D=s.diag(-1,-1,-1,1,1,1,1,1)
        eq((D*C*D)**2,C**2)
    T=s.diag(1,2,-3)
    C=red(T)
    bare=s.diag(C[:3,:3],C[3:,3:])
    print('without mixed term',bare.eigenvals())
    assert len(bare.eigenvals())>2
    # Ordered photon-only comparison at fixed transport, x and y pulse angles
    Z=G[3];X=G[2];e=I(8)[:,0];f=(e+I(8)[:,1])/s.sqrt(2)
    eq(X*Z*e,I(8)[:,1])
    cx,sx,cy,sy=s.symbols('cx sx cy sy',real=True)
    def prob(A):
        amp=(f.T*A*e)[0]
        return s.expand(amp*s.conjugate(amp))
    A=cx*I(8)-s.I*sx*Z;B=cy*I(8)-s.I*sy*X
    assert s.expand(prob(B*A)-prob(A*B)+2*cx*sx*cy*sy)==0
    print('photon analyzer difference',s.factor(prob(B*A)-prob(A*B)))
    # Two unit input traces, no assumption of identical mean probabilities
    print('axis fractions at diag(1,-1,0)',list((Z[:3,3:]*Z[3:,:3]).diagonal()))
    print('all mixed probabilities sum per sin²',s.trace(Z[:3,3:]*Z[3:,:3]))
