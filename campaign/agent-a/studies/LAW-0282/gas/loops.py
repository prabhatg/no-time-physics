"""No numerical integration. Forest-gauge Haar cubature vs weighted degree-two graph gas."""
from fractions import Fraction
from itertools import product
from math import prod
import sympy as sy

def quaternion(index,imag):
    a,b,c,d=[(-1 if index>=4 else 1)*int(j==index%4) for j in range(4)]
    return ((a+imag*b,c+imag*d),(-c+imag*d,a-imag*b))

def forest(E):
    # Each column with a distinct center spin frame is a distinct vertex.
    parent={v:v for e in E for v in e}
    def head(v):
        while parent[v]!=v:v=parent[v]
        return v
    cycles=[]
    for i,(u,v) in enumerate(E):
        if head(u)!=head(v):parent[head(u)]=head(v)
        else:cycles.append(i)
    return cycles

def gas(E):
    vertices=set(v for e in E for v in e)
    ans={}
    free={}
    for powers in product(range(3),repeat=len(E)):
        adj={v:[] for v in vertices}
        for (u,v),n in zip(E,powers):
            adj[u]+=[v]*n
            adj[v]+=[u]*n
        if any(len(s)>2 for s in adj.values()):continue
        paths=loops=0
        seen=set()
        for v in vertices:
            if v in seen or not adj[v]:continue
            stack=[v];deg=[]
            while stack:
                w=stack.pop()
                if w not in seen:
                    seen.add(w)
                    deg.append(len(adj[w]))
                    stack.extend(adj[w])
            if 1 in deg:paths+=1
            elif len(deg)>2:
                assert len(deg)%2==0
                loops+=1
        ans[powers]=2**paths*3**loops
        free[powers]=2**(paths+loops)
    return ans,free

# Evaluate an integer determinant modulo a prime exceeding its Hadamard bound.
P=998244353
I=pow(3,(P-1)//4,P)
assert sy.isprime(P) and I*I%P==P-1
units=[quaternion(i,I) for i in range(8)]
conjs=[quaternion(i,-I) for i in range(8)]
def det(B):
    d=1
    for j in range(len(B)):
        k=next((k for k in range(j,len(B)) if B[k][j]),None)
        if k is None:return 0
        if k!=j:B[k],B[j]=B[j],B[k];d=-d
        d=d*B[j][j]%P
        inv=pow(B[j][j],-1,P)
        for i in range(j+1,len(B)):
            q=B[i][j]*inv%P
            for k in range(j+1,len(B)):B[i][k]=(B[i][k]-q*B[j][k])%P
    return d

def exact(E,r):
    U=sorted({u for u,_ in E})
    V=sorted({v for _,v in E})
    assert not set(U)&set(V)
    edges=[(2*U.index(u),2*V.index(v)) for u,v in E]
    bound=prod((1+sum(s*s for (w,_),s in zip(E,r) if w==u))**2 for u in U)
    assert bound<P
    n,m=2*len(U),2*len(V)
    free=forest(E)
    total=0
    for un in product(range(8),repeat=len(free)):
        links=[0]*len(E)
        for j,b in zip(free,un):links[j]=b
        A=[[0]*m for _ in range(n)]
        C=[[0]*m for _ in range(n)]
        for (a,b),s,j in zip(edges,r,links):
            for k,l in product([0,1],repeat=2):
                A[a+k][b+l]=s*units[j][k][l]
                C[a+k][b+l]=s*conjs[j][k][l]
        B=[[(int(i==j)+sum(x*y for x,y in zip(A[i],C[j])))%P for j in range(n)] for i in range(n)]
        val=det(B)
        assert 1<=val<=bound
        total+=val
    return Fraction(total,8**len(free))

def evaluate(poly,r):
    return sum(v*prod(a**(2*n) for a,n in zip(r,p)) for p,v in poly.items())

def square():
    t=sy.symbols('r:4',real=True)
    ss=[]
    for j in range(8):
        D=sy.eye(2)
        A=sy.BlockMatrix([[D*t[0],D*t[1]],[D*t[2],sy.Matrix(quaternion(j,sy.I))*t[3]]]).as_explicit()
        ss.append(sy.expand((sy.eye(4)+A*A.H).det(method='berkowitz')))
    poly=sy.Poly(sum(ss)/8,*t)
    assert all(all(p%2==0 for p in a) for a in poly.monoms())
    c={tuple(i//2 for i in a):v for a,v in poly.terms()}
    expected,free=gas([(0,2),(0,3),(1,2),(1,3)])
    assert c==expected
    assert {p:v-free[p] for p,v in c.items() if v!=free[p]}=={(1,1,1,1):1}
    print("square terms",len(c),"cycle weight",c[1,1,1,1],"tree extrapolation",free[1,1,1,1])
    print("fixed holonomy quartic coefficients",*[sy.Poly(s,*t).coeff_monomial(prod(t)) for s in ss])

square()
squareEdges=[(0,3),(0,4),(1,4),(1,3)]
cases={'edge':[(0,3)],'path':squareEdges[:3],'square':squareEdges,
       'six':[(0,3),(1,3),(1,4),(2,4),(2,5),(0,5)],
       'K23':list(product(range(2),range(3,6))),
       'K33':list(product(range(3),range(3,6)))}
for name,E in cases.items():
    a,g=gas(E)
    for r in [[1]*len(E),([2] if len(E)==1 else [(j%3)+1 for j in range(len(E))])]:
        predicted=evaluate(a,r)
        control=evaluate(g,r)
        measured=exact(E,r)
        print(name,"".join(map(str,r)),8**len(forest(E)),measured,predicted,control)
        assert predicted==measured
        assert (measured==control)==(len(forest(E))==0)
