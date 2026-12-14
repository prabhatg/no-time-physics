"""All-order MC lift and mass selection by a missing-coordinate symmetry.
Run python branches/axes.py with LAW-0146 modules on PYTHONPATH or in cwd.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path.cwd()))
sys.path.append(str(Path(__file__).resolve().parents[2] / 'LAW-0146'))
from obstruction import (Model, basis, Span, compute, add, char, phase, G, mul,
                         cech, H, include, closed, sign)

def weight(u):
    i, j, _, x = u[:4]
    return phase(u[:4]) + ((x[m] + G[i][3][m] - G[j][3][m]) % 3,)

def restricted(u):
    i, j, k = u[:3]
    return i != 10 and j != 0 and not k & 1

def lift(q):
    v = {}
    for u, c in q.items():
        add(v, M.transfer(u, True), c)
    return v

def second_order(square):
    # Solve dz = a^2 in the restricted DGA. MC begins t a - t^2 z.
    sol = Span()
    for u in sub[1]:
        sol.push(maps[u], {u: -1})
    left, b = sol.reduce(M.retract(square), {})
    assert not left
    z = lift(b)
    v = square
    for n in range(7):
        h = H(v)
        add(z, h, sign(n))
        if not h:
            break
        v = M.delta(h)
    residual = cech(z)
    add(residual, M.delta(z))
    add(residual, square, -1)
    assert not residual and all(restricted(u) and weight(u) in span for u in z)
    return z

for f, axis, expect, fixed in [('1110', 22, (1, 0, 2), [19, 22]),
                               ('0111', 24, (1, 1, 1), [21, 24])]:
    m = f.index('0')
    M = Model(tuple(map(int, f)))
    E, _ = compute(M, True)
    V, dec = compute(M, False)
    A = [u for u in E[1] if not char(u)]
    w = weight(A[axis])
    span = {tuple(n*x % 3 for x in w) for n in range(3)}
    print(f, 'axis', axis, 'weight', w)
    for reps in (E, V):
        for d in (1, 2):
            for u, q in reps[d].items():
                assert all(weight(t) == weight(u) for t in q)
    assert [i for i,u in enumerate(A) if weight(u) in span] == fixed
    assert all(all(map(restricted, E[1][A[i]])) for i in fixed)
    assert not any(weight(u) in span for u in E[2])
    print('Full fixed H1 indices', fixed, 'fixed H2 zero')
    sub = {d: [u for u in U if restricted(u) and weight(u) in span]
           for d, U in basis(True).items()}
    maps = {}
    ranks = []
    for d, U in sub.items():
        block = Span()
        for u in U:
            maps[u] = M.transfer(u)
            assert all(restricted(v) and weight(v) == weight(u) for v in maps[u])
            block.push(maps[u], {})
        ranks.append(len(block.piv))
    assert list(sub) == [0, 1, 2, 3]
    dims = [len(U) for U in sub.values()]
    hs = [dims[d] - ranks[d] - (ranks[d-1] if d else 0) for d in sub]
    print('Restricted fixed dimensions', dims, 'differential ranks', ranks, 'H', hs)
    assert hs[2] == 0
    a = lift(E[1][A[axis]])
    closed(M, a)
    assert all(restricted(u) and weight(u) == w for u in a)
    square = mul(a, a)
    assert square
    z = second_order(square)
    print('Terms in a, square, checked primitive', len(a), len(square), len(z))
    B, C = list(V[1]), list(V[2])
    possible, actual = set(), {}
    phase_only = {(char(u),r,c) for c,u in enumerate(B) for r,v in enumerate(C)
                  if tuple((x-y)%3 for x,y in zip(weight(v),weight(u))) in span}
    def matching(edges, sector):
        # Maximum number of distinct rows with distinct columns.
        taken = {}
        def visit(c, seen):
            for s,r,j in sorted(edges):
                if s != sector or j != c or r in seen:
                    continue
                seen.add(r)
                if r not in taken or visit(taken[r], seen):
                    taken[r] = c
                    return True
            return False
        return sum(visit(c,set()) for c in range(len(B)))
    upper = tuple(matching(phase_only,k) for k in (0,2,1))
    print('Weight-only maximum matching',upper)
    if f == '1110':
        assert upper == (2,2,2)
    for c, u in enumerate(B):
        assert V[1][u] == {u: 1} and u[2] == 0
        p = include(u)
        closed(M, p)
        if u[1] == 10:
            assert not mul(a, p)
            continue  # every restricted cochain annihilates this column
        for r, v in enumerate(C):
            if tuple((x-y)%3 for x,y in zip(weight(v),weight(u))) in span:
                possible.add((char(u),r,c))
        left, out = dec[2].reduce(M.retract(mul(a, p)), {})
        assert not left
        for v, coeff in out.items():
            assert char(v) == char(u)
            actual[char(u),C.index(v),c] = coeff
    assert possible == set(actual)
    assert all(B[c][1] == 10 for _,_,c in phase_only-possible)
    print('Protected slots removed',sorted(phase_only-possible))
    print('Allowed (character,row,column), leading values',
          [(e, str(actual[e])) for e in sorted(possible)])
    assert len({r for _,r,c in possible}) == len({c for _,r,c in possible}) == len(possible)
    ranks = tuple(sum(h == j for h,_,_ in possible) for j in (0,2,1))
    assert ranks == expect
    p = tuple(n-r for n,r in zip((6,4,4), ranks))
    beta = tuple(3*(p[i]+p[j]) for i,j in ((1,2),(0,1),(0,2)))
    print('Exact formal ranks', ranks, 'pairs', p, 'conditional b', beta)
