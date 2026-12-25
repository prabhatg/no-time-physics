from z3 import Solver, Real, Int, sat, unsat, Or
from itertools import product
I=[[1,0,0],[0,1,0],[0,0,1]]
X=[[1,0,0],[0,0,-1],[0,1,0]]
Y=[[0,0,1],[0,1,0],[-1,0,0]]
def mul(A,B):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def eq(A,B):
    return [x==y for a,b in zip(A,B) for x,y in zip(a,b)]
def mat(name):
    return [[Real(name+str(i)+str(j)) for j in range(3)] for i in range(3)]
def trace(A):
    return sum(A[i][i] for i in range(3))
def scalar(A):
    return [[i*A[0][0] for i in r] for r in I]
def tr(A):
    return list(map(list,zip(*A)))
tot={"sat":0,"unsat":0}
def check(label,c,ans):
    s=Solver()
    s.set(timeout=15000)
    s.add(c)
    a=s.check()
    print(label,a)
    assert a==ans
    tot[str(a)]+=1
    if a==sat:
        m=s.model()
        assert all(bool(m.eval(t,model_completion=True)) for t in s.assertions())

# Two vertices with a tree and two extra edges, in tree gauge
A,B=mat("a"),mat("b")
def links(r,s):
    return eq(A,B)+eq(mul(B,X),mul(r,A))+eq(mul(B,Y),mul(s,A))
check("two independent quarter turns",links(X,Y)+eq(A,I),sat)
check("relative map beyond scalar",links(X,Y)+[Or(*[x!=y for u,v in zip(A,scalar(A)) for x,y in zip(u,v)])],unsat)
check("rival only tree and first return",eq(A,B)+eq(mul(B,X),mul(X,A))+eq(A,I),sat)
check("rival any nonzero intertwiner",links(X,X)+[Or(*[x!=0 for r in A for x in r])],unsat)
print("single, mixed, rival mixed",trace(X),trace(Y),trace(mul(X,Y)),trace(mul(X,X)))
G=mat("g")
gx=eq(mul(tr(X),mul(G,X)),G)
gy=eq(mul(tr(Y),mul(G,Y)),G)
check("one return anisotropic ruler",gx+eq(G,[[2,0,0],[0,1,0],[0,0,1]]),sat)
check("two returns anisotropic ruler",gx+gy+[Or(*[x!=y for u,v in zip(G,scalar(G)) for x,y in zip(u,v)])],unsat)
t,c=Int("t"),Real("c")
check("torus sub-sixty", [t==1+2*c,2*c>1,c<1],unsat)
check("torus boundary", [t==1+2*c,2*c==1],sat)
# Hexagonal primitive translations realise the endpoint
H=[[0,-1,0],[1,1,0],[0,0,1]]
F=[[2,1,0],[1,2,0],[0,0,1]]
assert trace(H)==2 and mul(tr(H),mul(F,H))==F
for n in range(3,11):
    q=Real("q")
    check("rank %d diagonal observable"%n,[q==a*a for a in [1,-1]+[0]*(n-2)],unsat)
# Rational commutator quotient represented by kernel's orthogonal projector.
# Same conjugation as the ruler. Every proper invariant projector has trace 1 or 2.
check("proper wedge quotient",gx+gy+[Or(trace(G)==1,trace(G)==2)]+eq(mul(G,G),G),unsat)
print("sat",tot["sat"],"unsat",tot["unsat"])

# Endpoint records on two Cayley graphs, no imposed embedding.
def step(v,i,d):
    x=list(v[:3])
    a=list(v[3:])
    for l,(s,t) in enumerate([(0,1),(0,2),(1,2)]):
        if t==i:
            a[l]+=d*x[s]
    x[i]+=d
    return tuple(x+a)
zero=(0,)*6
def walk(word):
    v=zero
    for i,d in word:
        v=step(v,i,d)
    return v
for i in range(3):
    for j in range(i+1,3):
        w=[(i,1),(j,1),(i,-1),(j,-1)]
        v=walk(w)
        assert v[:3]==zero[:3] and sum(v[3:])==1
        print("rectangle",i,j,v)
ball={zero}
front=ball.copy()
for r in range(1,9):
    front={step(v,i,d) for v in front for i,d in product(range(3),[-1,1])}-ball
    ball.update(front)
    flat={v[:3] for v in ball}
    assert len(flat)==(4*r**3+6*r*r+8*r+3)//3
    print("radius, ordinary and central-extension counts",r,len(flat),len(ball))
