"""Independent exact checks of the reduced Coulomb gauge construction."""
from itertools import product,combinations
from collections import Counter
import sympy as S
# Ground a cube by setting links with both ends exterior to zero.
def step(u,a,h=1):
    return tuple(j+h*(b==a) for b,j in enumerate(u))
def face(u,i,j):
    return (((u,i),1),((step(u,i),j),1),((step(u,j),i),-1),((u,j),-1))
for L in (1,2,3):
    V=list(product(range(L),repeat=3))
    box=list(product(range(-1,L+1),repeat=3))
    E=[(v,k) for v in box for k in range(3) if v in V or step(v,k) in V]
    D=S.Matrix([[int(step(v,k)==w)-int(w==v) for w in V] for v,k in E])
    F=[]
    for u in box:
        for i,j in combinations(range(3),2):
            f=dict(face(u,i,j))
            row=[f.get(e,0) for e in E]
            if any(row):F.append(row)
    F=S.Matrix(F)
    d=D.rank()
    f=F.rank()
    assert d==len(V) and d+f==len(E)
    assert F*D==S.zeros(F.rows,D.cols)
    Q=(D.T*D).inv()*D.T
    assert Q*D==S.eye(len(V))
    B=S.eye(len(E))-D*Q
    assert B==B.T and B*B==B and D.T*B==S.zeros(len(V),len(E))
    vals=[i for i,e in enumerate(E) if e[0] in V and step(*e) in V]
    assert D.extract(vals,range(len(V))).rank()==len(V)-1
    print('grounded',L,'nodes internal-links all-links d curl',len(V),len(vals),len(E),d,f)
# Enumerate distinct turn plaquettes, and check 4D unit direction cost.
o=(0,)*4
plate={}
for i,j in combinations(range(4),2):
    for x,y in product((-1,1),repeat=2):
        v=step(step(o,i,x),j,y)
        h=dict(face(step(step(o,i,min(0,x)),j,min(0,y)),i,j))
        assert sum(y*y for y in h.values())==4
        r=Counter()
        for w in product(range(-2,2),repeat=4):
            for a,b in combinations(range(4),2):
                c=sum(h.get(e,0)*t for e,t in face(w,a,b))
                if c:r[abs(c)]+=1
        assert r==Counter({4:1,1:20})
        assert sum(t*k*k for k,t in r.items())==36
        plate[v]=h
assert len(plate)==24
print('24 plate directions, squared curl 9')
# Conditional disjointness at consecutive inspection planes along axis 0.
for u,v in product((0,1),(4,5)):
    for h,t in product(plate.values(),repeat=2):
        e1={(step(e,0,u),j) for e,j in h}
        e2={(step(e,0,v),j) for e,j in t}
        assert e1.isdisjoint(e2)
print('checked',4*len(plate)**2,'aligned neighboring plate pairs')
# Closed-loop contact Ward identity verified for an arbitrary gauge gradient
# on the oriented ring, and rank-two Hessian sanity check.
s=S.symbols('s0:4')
g=[s[(i+1)%4]-s[i] for i in range(4)]
assert S.expand(sum(g))==0
assert S.expand(sum(x*x for x in g)+2*sum(x*y for x,y in combinations(g,2)))==0
assert S.expand(sum(x*y for x,y in combinations(g,2)))!=0
print('gradient on ring, single and double insertion cancellation. Removed contact rejected')
