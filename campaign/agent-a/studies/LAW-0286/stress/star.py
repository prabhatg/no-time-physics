"""Local force, linear stress, and matched periodic tensions."""
from itertools import combinations, product
from sympy import Matrix
from z3 import Real, Solver, Sum, sat, unsat

axes = [tuple(int(i == j) for i in range(4)) for j in range(4)]
neg = lambda v: tuple(-t for t in v)
roots = [tuple(x*axes[i][k]+y*axes[j][k] for k in range(4))
         for i,j in combinations(range(4),2) for x,y in product((1,-1),repeat=2)]
ij = [(i,j) for i in range(4) for j in range(i,4)]
def tensor(rays):
    return Matrix([[r[i]*r[j] for r in rays] for i,j in ij])
def target(a,b):
    return [a, b, 0, 0, -a, 0, 0, 0, 0, 0]

for rays,want in [(axes,(0,0)),(axes+list(map(neg,axes)),(4,4)),(roots,(20,10))]:
    F = Matrix(rays).T
    T = tensor(rays)
    basis = F.nullspace()
    K = Matrix.hstack(*basis) if basis else Matrix.zeros(len(rays),0)
    counts = (K.cols,(T*K).rank())
    assert counts == want and F.col_join(T).rank() == F.rank()+counts[1]
    print("rays",len(rays),"force rank",F.rank(),"balanced dimension",K.cols,
          "stress rank",counts[1],"joint kernel",K.cols-counts[1])
    w = [Real('w%d'%i) for i in range(len(rays))]
    vals = [Sum([int(x)*t for x,t in zip(row,w)]) for row in F.col_join(T).tolist()]
    for name,a,b,expected in [('plus',1,0,len(rays)>=8),('cross',0,1,len(rays)==24)]:
        s=Solver()
        s.add([u==d for u,d in zip(vals,[0]*4+target(a,b))])
        result=s.check()
        assert result==(sat if expected else unsat)
        if expected:
            model=s.model()
            assert all(model.eval(u==d) for u,d in zip(vals,[0]*4+target(a,b)))
        print(len(rays),name,result)
    assert any(x for x in F[:,0])

isotropic=Matrix([1]*24)
assert F*isotropic==Matrix.zeros(4,1)
assert list(T*isotropic)==[12*int(i==j) for i,j in ij]
print("equal unit tensions give 12 I")

def load(r,a,b):
    return b*r[0]*r[1]+a*(r[0]**2-r[1]**2)*r[3]**2

# Multiply physical tensions by four. The amplitudes can vary by layer.
for N in [4,6,8]:
    for a,b in [(1,0),(0,1),(2,-3)]:
        field = [tuple(load(r,a*(i+1),b*(i+1)) for r in roots) for i in range(N)]
        for i,w in enumerate(field):
            assert F*Matrix(w)==Matrix.zeros(4,1)
            assert list(T*Matrix(w))==target(4*a*(i+1),4*b*(i+1))
        sites=0
        for x in product(range(N),repeat=4):
            if sum(x)%2:continue
            sites+=1
            for j,r in enumerate(roots):
                y=tuple((u+v)%N for u,v in zip(x,r))
                assert sum(y)%2==0
                assert field[x[2]][j]==field[y[2]][roots.index(neg(r))]
        print("period",N,"sites",sites,"scale",a,b,"matched directed edges",sites*24)
# Unbalanced counterexample with shared edge tensions: excite just one bond.
assert tuple(F[:,0])==roots[0] and tuple(F[:,roots.index(neg(roots[0]))])==neg(roots[0])
print("single shared bond forces",roots[0],neg(roots[0]))
# Nonnegative tensions cannot give nonzero traceless stress.
s=Solver()
p=[Real('p%d'%j) for j in range(24)]
s.add([v>=0 for v in p])
s.add(2*Sum(p)==0,Sum([r[0]*r[1]*v for r,v in zip(roots,p)])==1)
assert s.check()==unsat
print("nonnegative cross at zero trace",unsat)
