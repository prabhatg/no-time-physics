"""Check 12-by-9 harmonic matrix from the original edges, without SVD cutoffs."""
from stencil import stencil
import sympy as s
c,d=s.symbols('c d')
def formula(C,D):
    W=s.zeros(12,9)
    for n in range(3):
        i,j=[r for r in range(3) if r!=n]
        for a in range(2):
            W[2*i+a,2*n+a]=2*C[j]
            W[2*j+a,2*n+a]=2*C[i]
            W[6+2*n:8+2*n,2*n+a]=s.Matrix([-1,-1])
            W[2*n+a,6+n]=-2*C[n]*D[i]*D[j]
        for r in range(3):
            v=-D[n]**2 if n==r else D[n]*D[r]
            W[6+2*r:8+2*r,6+n]=s.Matrix([v,-v])
    return W

def direct(flags):
    z=s.Symbol('z') # phase of half a step
    W=s.zeros(12,9)
    for n in range(3):
        i,j=[r for r in range(3) if r!=n]
        for col,sh,a in [(2*n,False,0),(2*n+1,False,1),(6+n,True,0)]:
            for (u,v,copy),m in stencil(i,j,sh,a).items():
                R=[v[l]-u[l] for l in range(3)]
                active=[l for l,r in enumerate(R) if r]
                if len(active)==1:r=2*active[0]+copy
                else:r=6+2*R.index(0)+int(sum(R)==0)
                phase=sum(flags[l]*(v[l]+u[l]-int(l!=n)) for l in range(3))
                W[r,col]+=m*z**phase
    C=[(z**f+z**(-f))/2 for f in flags]
    D=[(z**f-z**(-f))/s.I for f in flags]
    assert all(s.expand(e)==0 for e in W-formula(C,D))
    return W
for flags in [(0,0,1),(1,1,1),(1,2,3)]:direct(flags)
print('direct stencil Laurent identities passed')
W=formula([1,1,c],[0,0,d])
G=W.T*W
assert G[6:,6:]==s.diag(0,0,2*d**4) and G[:6,6:]==s.zeros(6,3)
plus=s.Matrix([1,1,-1,-1,0,0,0,0,0])/2
assert (G*plus-(4*c*c+4)*plus).applyfunc(s.expand)==s.zeros(9,1)
print('axis six-square determinant',s.factor(G[:6,:6].det()),'shear',list(G[6:,6:].diagonal()))
W=formula([c]*3,[d]*3)
G=W.T*W
P=s.zeros(9,9)
for i in range(3):
    P[2*i,i]=P[2*i+1,i]=P[2*i,3+i]=1/s.sqrt(2)
    P[2*i+1,3+i]=-1/s.sqrt(2)
    P[6+i,6+i]=1
M=(P.T*G*P).applyfunc(s.expand)
assert P.T*P==s.eye(9)
for name,r in [('singlet',2),('doublet',-1)]:
    # On 3 equivalent normals the off-diagonal adjacency has eigenvalues 2,−1.
    A=s.zeros(3)
    for i in range(3):
        for j in range(3):
            B=M[3*i:3*i+3,3*j:3*j+3]
            assert B==B[0,0]*s.eye(3)+B[0,1]*(s.ones(3)-s.eye(3))
            A[i,j]=B[0,0]+r*B[0,1]
    assert A[1,0]==A[1,2]==0
    low=s.factor((A[2,2]-A[0,2]**2/A[0,0])/d**4).subs(c,1)/9
    print(name,A,'leading soft coefficient per k^4',low)
    assert low=={'singlet':s.Rational(2,5),'doublet':s.Rational(4,3)}[name]
# For q along z the segment integral on every inclined bond is I.
# Express each diagonal record as a polynomial in z_phase and I.
p,I=s.symbols('p I')
for n in range(3):
    i,j=[r for r in range(3) if r!=n]
    for sh in [False,True]:
        A=s.zeros(3)
        for (u,v,copy),m in stencil(i,j,sh).items():
            r=s.Matrix(v)-s.Matrix(u)
            A+=m*(r*r.T)*p**min(u[2],v[2])*(I if r[2] else 1)
        trace=s.expand(A.trace())
        plus=s.expand(A[0,0]-A[1,1])
        if not sh and n!=2:assert trace==p+1-2*I and plus==(-1)**(n+1)*trace
        else:assert trace==plus==0
        print('normal',n,'shear',sh,'trace',trace,'plus',plus)
