from itertools import combinations,permutations,product
from collections import defaultdict
from fractions import Fraction as Q
import z3 as z
import json,sys
def embed(n,E,free=False):
    x=[[z.Int(f'x_{i}_{j}') for j in range(3)] for i in range(n)]
    t=[z.Int(f't_{i}') for i in range(n)] if free else list(range(n))
    s=z.SolverFor('QF_LIA')
    s.add(*[v==0 for v in x[0]],t[0]==0)
    for i,j in combinations(range(n),2):
        if free:s.add(t[j]>t[i],t[j]<=12)
        ok=z.And([sum(a*(u-v) for a,u,v in zip(sign,x[i],x[j]))<=2*(t[j]-t[i]) for sign in product([-1,1],repeat=3)])
        s.add(ok if (i,j) in E else z.Not(ok))
    if s.check()!=z.sat:
        assert not free
        return embed(n,E,True)
    m=s.model()
    return [[m.eval(z.IntVal(0)+t[i]).as_long()]+[m.eval(v).as_long() for v in x[i]] for i in range(n)]
Z=(0,0,0)
def lap(g,d):
    out=defaultdict(Q)
    for p,v in g.items():
        out[p]+=2*d*v
        for j in range(d):
            for a in [-1,1]:
                q=list(p)
                q[j]+=a
                out[tuple(q)]-=v
    return out
K=[{},lap(lap({Z:Q(1,4)},2),2)]
def impulse(n,p):
    while len(K)<=n:
        v=K[-1]
        w=lap(v,3)
        K.append({a:2*v.get(a,0)-b/4-K[-2].get(a,0) for a,b in w.items()})
    return K[n].get(p,0)
build='--make' in sys.argv
f=open('embeddings.dat','w' if build else 'r')
seen=total=0
print('size orders extensions variable-time nonzero-response orders')
for n in range(1,6):
    C=list(combinations(range(n),2))
    m=b=h=l=0
    for r in range(1<<len(C)):
        E={p for j,p in enumerate(C) if (r>>j)&1}
        if any((i,j) in E and (j,k) in E and (i,k) not in E for i,j,k in combinations(range(n),3)):continue
        if build:
            a=embed(n,E)
            print(json.dumps(a),file=f)
        else:a=json.loads(f.readline())
        m+=1
        h+=int(any(x[0]!=i for i,x in enumerate(a)))
        R={}
        for i,j in C:
            dt=a[j][0]-a[i][0]
            p=tuple(u-v for u,v in zip(a[j][1:],a[i][1:]))
            assert dt>0 and ((sum(map(abs,p))<=2*dt)==((i,j) in E))
            y=impulse(dt,p)
            if (i,j) not in E:assert y==0
            if y:R[j,i]=y
        l+=bool(R)
        for u in permutations(range(n)):
            if any(u.index(i)>u.index(j) for i,j in E):continue
            H={(j,i):R.get((j,i),0)-R.get((i,j),0) for i,j in combinations(u,2)}
            assert {k:v for k,v in H.items() if v}==R
            b+=1
    print(n,m,b,h,l)
    seen+=m
    total+=b
assert (seen,total)==(407,6389)
if not build:assert not f.read()
