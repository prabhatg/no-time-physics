import itertools as it
import z3
def faces(cell):
    return [(cell[:i]+cell[i+1:],(-1)**i) for i in range(len(cell))]
def down(chain):
    ans={}
    for cell,v in chain.items():
        for c,s in faces(cell):ans[c]=ans.get(c,0)+s*v
    return ans
def test(label,f,want):
    s=z3.Solver()
    s.add(f)
    r=s.check()
    assert r==want
    print(label,r)
def var(c):return z3.Real('a'+''.join(map(str,c)))
T={c:var(c) for c in it.combinations(range(7),4)}
J=down(T)
edges=down(J)
test('any current divergence',z3.Or([x!=0 for x in edges.values()]),z3.unsat)
def gauge(j):
    return sum(v*sum(s*var(c) for c,s in faces(f)) for f,v in j.items())
test('gauge variation',gauge(J)!=0,z3.unsat)
del J[(0,1,2)]
test('open variation',gauge(J)!=0,z3.sat)
q,m,g=z3.Reals('q m g')
test('negative spectral weight',z3.And(q>0,m>0,g*g*q/(q+m)<0),z3.unsat)
