"""Signed permutation orbits of real symmetric quadratic forms on h_ab."""
from itertools import permutations, combinations_with_replacement as cr
from collections import Counter, defaultdict
import sympy as S
import z3 as z

D=range(4)
pairs=list(cr(D,2))
for degree in (0,2,4):
    def orbit(u,v,p):
        def move(r):
            def image(q):return tuple(sorted(r[j] for j in q))
            return (*sorted((image(u),image(v))),image(p))
        return min(map(move,permutations(D)))
    classes=defaultdict(list)
    for u,v in cr(pairs,2):
        for p in cr(D,degree):
            if any(n%2 for n in Counter(u+v+p).values()):continue
            classes[orbit(u,v,p)].append((u,v,p))
    rows=defaultdict(Counter)
    for j,cl in enumerate(classes.values()):
        for u,v,p in cl:
            # Replace either h by p_i xi_j+p_j xi_i
            for b,(a,c) in ((u,v),(v,u)):
                for i,k in ((a,c),(c,a)):
                    rows[b,k,tuple(sorted(p+(i,)))][j]+=1
    r=len(classes)
    A=S.Matrix([[row[j] for j in range(r)] for row in rows.values()])
    basis=A.nullspace()
    print('degree',degree,'monomials',sum(map(len,classes.values())),
           'orbits',r,'constraints',A.rows,'rank',A.rank(),'nullity',len(basis))
    for j,key in enumerate(classes):
        print(j,key,*[v[j] for v in basis])
    assert all(A*v==S.zeros(A.rows,1) for v in basis)
    if degree==2:
        p=S.Matrix(S.symbols('p0:4'))
        f=S.symbols('h0:10')
        H=S.Matrix(4,4,lambda i,j:f[pairs.index(tuple(sorted((i,j))))])
        F=p.dot(p)*((H*H).trace()-H.trace()**2)-2*(H*p).dot(H*p)+2*H.trace()*p.dot(H*p)
        def term(u,v,m):
            return f[pairs.index(u)]*f[pairs.index(v)]*S.prod(p[i] for i in m)
        cf=[F.expand().coeff(term(*cl[0])) for cl in classes.values()]
        assert (sum(c*sum(term(*t) for t in cl) for c,cl in zip(cf,classes.values()))-F).expand()==0
        print('Einstein trace-adjusted coefficients',cf)
        assert len(basis)==1 and A*S.Matrix(cf)==S.zeros(A.rows,1)
    x=z.Reals(' '.join(f'x{i}' for i in range(r)))
    solver=z.SolverFor('QF_LRA')
    for row in rows.values():solver.add(sum(n*x[j] for j,n in row.items())==0)
    # Quotient away each free coordinate and search for anything else.
    for j in set(range(r))-set(A.rref()[1]):solver.add(x[j]==0)
    solver.add(z.Or([v!=0 for v in x]))
    print('extra direction',solver.check())
    assert solver.check()==z.unsat
