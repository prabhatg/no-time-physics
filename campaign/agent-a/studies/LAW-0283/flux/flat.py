"""Flat Z2 twist on the coned D4 torus using covering coordinates."""
from itertools import product,combinations
import z3
N=4
zero=(0,)*4
period=lambda p:tuple(i%(2*N) for i in p)
add=lambda a,b:tuple(i+j for i,j in zip(a,b))
edges={}
triangles=set()
short=[r for r in product(range(-2,3),repeat=4) if sum(i*i for i in r)==4]
assert len(short)==24
def old(x):
    return not any(i%2 for i in x) and sum(x)%4==2
def edge(a,b):
    v,w=period(a),period(b)
    assert v!=w
    e=tuple(sorted((v,w)))
    tag=(a[0]//(2*N)-b[0]//(2*N))%2
    assert edges.setdefault(e,tag)==tag
    return e
for c in product(range(2*N),repeat=4):
    if len({x%2 for x in c})>1 or old(c):continue
    near=[add(c,r) for r in short if old(add(c,r))]
    assert len(near)==8
    for face in combinations(near,4):
        if any(all(i+j==2*k for i,j,k in zip(a,b,c)) for a,b in combinations(face,2)):continue
        for a,b,d in combinations((c,)+face,3):
            tri=tuple(sorted((edge(a,b),edge(b,d),edge(d,a))))
            triangles.add(tri)
assert all(sum(edges[e] for e in tri)%2==0 for tri in triangles)
assert len(edges)==36*N**4//2
line=[(2*i,0,0,0) for i in range(N+1)]
path=[edge(a,b) for a,b in zip(line,line[1:])]
assert sum(edges[e] for e in path)%2==1
print('period, edges, triangles, winding parity',N,len(edges),len(triangles),1)
f={v:z3.Bool(str(v)) for e in path for v in e}
s=z3.Solver()
for e in path:s.add(z3.Xor(*[f[v] for v in e])==bool(edges[e]))
r=s.check()
assert r==z3.unsat
print('twist cannot be a vertex difference',r)
