"""Direct order k² metric kernel on the n=4 F4 coned quotient."""
from collections import Counter
from itertools import product,combinations
from math import comb
from fractions import Fraction as F
import numpy as np
import z3

def test(tag,expected,*constraints):
    s=z3.Solver()
    s.add(*constraints)
    assert s.check()==expected
    print(tag,expected)
a,b,c,d=z3.Ints('a b c d')
old=[a,b,c,d]
m=z3.IntVector('marks',4)
s=z3.IntVector('spokes',4)
rules=[t>=0 for t in (*m,*s)]+[m[i]+s[i]==1 for i in range(4)]+[sum(m)==2,sum(s)==2]
test('repeated class',z3.unsat,*rules,m[0]==2)
test('mark hits active R spoke',z3.unsat,*rules,m[0]==1,s[0]==1)
# Example where both marks reach chord rays at the R center.
r,u,v=z3.Ints('r u v')
chord=z3.IntVector('chord',4)
test('marks on same center as R via chord endpoints',z3.sat,*rules,
    *[chord[i]+s[i]==1 for i in range(4)],u==r,v==r,r==0,
    m[0]==1,m[1]==1,chord[0]==1,chord[1]==1)
test('triangular parity',z3.unsat,*[t>=0 for t in old],a+b+c+d==2,(a%2)==0,(b%2)==0,(c%2)==0,(d%2)==0,z3.Not(z3.Or(*[t==2 for t in old])))

# Enumerate the six color choices at every active center. The fourth row is split
# among r, s and t. Count graph components directly (no missing-path rule).
def weight(rows):
    adj={}
    for i,row in enumerate(rows):
        for j,color in enumerate(row):
            if color is None:continue
            u,v=(i,color),(100+j,color)
            adj.setdefault(u,[]).append(v)
            adj.setdefault(v,[]).append(u)
    if any(len(a)>2 for a in adj.values()):return 0
    seen=set();w=1
    for x in adj:
        if x in seen:continue
        todo=[x];closed=True
        while todo:
            u=todo.pop()
            if u in seen:continue
            seen.add(u)
            closed &= len(adj[u])==2
            todo.extend(adj[u])
        w*=3 if closed else 2
    return w

colors=[[int(i in subset) for i in range(4)] for subset in combinations(range(4),2)]
modes=[(0,0,0),(0,1,1),(0,0,1),(0,1,0),(0,1,2)]
extra=Counter();hist=Counter();W=0;num=0
for rows in product(colors,repeat=3):
    baseline=weight(rows)
    if baseline==0: continue
    W+=baseline
    missing=tuple(2-sum(c) for c in zip(*rows))
    hist[missing]+=baseline
    for mode in modes:
        r,i,j=mode
        after=0
        for fills in product([0,1],repeat=4):
            z=[[None]*4 for _ in range(3)]
            centers=(r,r,i,j)
            for t,u in enumerate(fills):z[centers[t]][t]=u
            term=weight(list(rows)+z)
            if term:assert fills==missing
            after+=term
        closed=sum(missing[i]==missing[j] and centers[i]==centers[j] for i,j in combinations(range(4),2))
        assert F(after,baseline)==F(3,2)**closed
        extra[mode]+=after
        num+=1
assert W==936 and len(hist)==6 and set(hist.values())=={156}
print('baseline graph',W,'missing colors',sorted(hist.items()))
for x,w in zip(modes,[F(9,4),F(17,12),F(3,2),F(3,2),F(7,6)]):
    assert F(extra[x],W)==w
    print('R,S,T',x,extra[x],w)
print('completed graph contractions including rejected assignments',num*16)
Z=comb(12,4)*16**4*extra[0,0,0]
print('G4',Z)
assert Z==68319313920
def coefficient(i,j):
    base=set(range(12))-{i,j}
    count=0
    for stars in combinations(base,3):
        for r in set(range(12))-set(stars):
            order=[]
            for center in (r,i,j):
                if center not in order:order.append(center)
            key=tuple(order.index(y) for y in (r,i,j))
            count+=extra[key]*16**4
    return F(256*count,Z)
A=coefficient(0,0)
B=coefficient(0,1)
assert A==F(41728,81) and B==F(274432,891)
print('ordered marked bonds, same and different centers',A,B)
control=[F(256*comb(c,3)*9*W*16**4,Z) for c in (11,10)]
print('control ignoring cycle closure at all added centers',*control)
assert A>control[0] and B>control[1]

# Construct quotient by direct modular reduction and classify short link directions.
I=np.eye(4,dtype=int)
x,y,z,t=I
def rep(v):
    return min(tuple(int(i%4) for i in v),tuple(int((i+2)%4) for i in v))
short=[*list(2*I),*list(-2*I),*map(np.array,product([-1,1],repeat=4))]
old=sorted({rep(2*i) for i in I})
edges=[(u,rep(u+r),r) for u in map(np.array,old) for r in short]
centers=sorted({v for u,v,r in edges})
assert len(centers)==12 and len(edges)==96
assert set(Counter((tuple(u),v) for u,v,r in edges).values())=={2}
for v in centers:
    for u in old:
        pair=[r for w,q,r in edges if v==q and tuple(w)==u]
        assert np.all(pair[0]==-pair[1])
D=np.array([[0 if np.array_equal(u,v) else (A if i==j else B) for v,j,_ in edges] for u,i,_ in edges],object)
P=lambda a:np.outer(a,a)
S=lambda a,b:np.outer(a,b)+np.outer(b,a)
basis=[P(a) for a in I]+[S(a,b) for a,b in combinations(I,2)]
tests=[(t,S(x,y)),(t,P(x)-P(y)),(x+y,S(x-y,z)),(x+y,P(x-y)-2*P(z)),(t,P(t)),(t,S(x,t)),(t,P(x)),(t,P(x)+P(t)),(x+y,P(x)+S(x,y)),(x-y,S(x+y,z)),(x-y,P(x+y)-2*P(z))]
def matrix(q):
    assert sum(q)%2==0
    W=np.zeros((2,96,10),object)
    for e,(u,v,r) in enumerate(edges):
        for endpoint in (u,u+r):
            ph=int(q@endpoint)%4
            W[ph%2,e]+=np.array([int((1-2*(ph//2))*r@a@r) for a in basis],object)
    return sum(w.T@D@w for w in W)*F(1,64*4)
def entry(h,M):
    a=np.array([int((h*u).sum()//(u*u).sum()) for u in basis],object)
    return (a@M@a)/int((h*h).sum())
zero=matrix(0*t)
M=matrix(x+y)
M2=matrix(x-y)
mirror=np.array([1,1,1,1,-1,1,1,-1,-1,1],object)
assert np.array_equal(M2,M*np.outer(mirror,mirror))
assert entry(tests[2][1],M)==entry(tests[9][1],M2) and entry(tests[3][1],M)==entry(tests[10][1],M2)
for name,m in [('uniform',zero),('first xy',M)]:
    print(name)
    for row in m:print(*row)
U=entry(S(x,y),zero)
V=entry(P(x),zero)-U
print('uniform shear and trace',U,V)
for q,h in tests:
    assert entry(h,zero)==U+V*F(int(np.trace(h))**2,int((h*h).sum()))
    print('projected',entry(h,zero),entry(h,M if q[1]>0 else M2) if sum(q)%2==0 else 'forbidden')
