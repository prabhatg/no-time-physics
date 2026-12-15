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
            if max(Counter(u+v+p).values())>2:continue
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
    assert all(A*v==S.zeros(A.rows,1) for v in basis)
    x=z.Reals(' '.join(f'x{i}' for i in range(r)))
    solver=z.SolverFor('QF_LRA')
    for row in rows.values():solver.add(sum(n*x[j] for j,n in row.items())==0)
    # Quotient away each free coordinate and search for anything else.
    for j in set(range(r))-set(A.rref()[1]):solver.add(x[j]==0)
    solver.add(z.Or([v!=0 for v in x]))
    print('extra direction',solver.check())
    assert solver.check()==z.unsat
    if degree==4:
        assert len(basis)==2
        def evaluate(Q,H):
            def value(u,v,p):return H[u]*H[v]*S.prod(Q[i] for i in p)
            return S.Matrix([[sum(value(*m) for m in cl) for cl in classes.values()]])
        Y=S.diag(0,1,-1,0)
        Z=S.zeros(4);Z[1,2]=Z[2,1]=1
        P=S.Matrix.vstack(*(evaluate([1,0,0,S.I],T) for T in (Y,Z)))
        print('quartic on-shell two-polarization map',P*S.Matrix.hstack(*basis))
        assert (P*S.Matrix.hstack(*basis)).rank()==2
        b=S.Matrix([S.Rational(1,3)]*2)
        V=S.linsolve((A.col_join(P),S.zeros(A.rows,1).col_join(b)))
        print('unique coefficients',V)
        # Corner TT e1 ⊗ e1 − e2 ⊗ e2 using normalized transverse axes
        u,v=S.Matrix([1,-1,0,0]),S.Matrix([1,1,-2,0])
        H=u*u.T/2-v*v.T/6
        C=(evaluate([2,2,2,1],H)-evaluate([2,2,2,0],H))/2
        print('corner basis slopes',C*S.Matrix.hstack(*basis))
        print('TT slope',1+(C*S.Matrix(next(iter(V))))[0])
        t=z.SolverFor('QF_LRA')
        for row in rows.values():t.add(sum(n*x[j] for j,n in row.items())==0)
        for row in P.tolist():t.add(3*sum(int(n)*x[j] for j,n in enumerate(row))==1)
        t.add(1+sum(z.RealVal(str(n))*x[j] for j,n in enumerate(C))>=0)
        print('simultaneous Ward, two improvements and slope nonnegative',t.check())
        assert t.check()==z.unsat
