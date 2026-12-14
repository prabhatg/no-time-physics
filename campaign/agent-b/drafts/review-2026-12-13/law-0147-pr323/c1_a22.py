"""Agent B independent checks of the 1110 a22 all-order branch (PR #323).
Uses only the LAW-0146 model (ambient.py, obstruction.py) for cohomology bases.
(1) Serre duality on the enlarged weights: H2 weights = E - H1 weights, E=(0,0,0,0,2).
    Gives dim of K-fixed H2 without the restricted transfer.
(2) Symmetry upper bound on charged mass ranks by bipartite matching on weights.
(3) Linear (first-order) masses: lower bound.
"""
import sys
from collections import Counter
from itertools import product
from obstruction import Model, compute, char, phase, G, mul, include, closed
from ambient import Q

def run(f, axis, fixed_expect):
    m = f.index('0')
    def wt(u):
        i, j, _, x = u[:4]
        return phase(u[:4]) + ((x[m] + G[i][3][m] - G[j][3][m]) % 3,)
    M = Model(tuple(map(int, f)))
    E, _ = compute(M, True)
    V, dec = compute(M, False)
    for d in (1, 2):
        for u, q in E[d].items():
            assert len({wt(t) for t in q}) == 1
    h1 = Counter((char(u), wt(u)) for u in E[1])
    h2 = Counter((char(u), wt(u)) for u in E[2])
    E5 = (0, 0, 0, 0, 2)
    dual = Counter(((-c) % 3, tuple((e - x) % 3 for e, x in zip(E5, w))) for (c, w), n in h1.items() for _ in range(n))
    print(f, 'H1 classes', sum(h1.values()), 'H2 classes', sum(h2.values()))
    print('Serre weight duality H2 == E - H1 (all characters):', dual == h2)
    A = [u for u in E[1] if not char(u)]
    w = wt(A[axis])
    span = {tuple(n * x % 3 for x in w) for n in range(3)}
    fixed1 = [i for i, u in enumerate(A) if wt(u) in span]
    fixed2_dual = sum(1 for u in A if tuple((e - x) % 3 for e, x in zip(E5, wt(u))) in span)
    fixed2_direct = sum(1 for u in E[2] if not char(u) and wt(u) in span)
    print('axis', axis, 'weight', w, 'K-fixed H1', fixed1, 'K-fixed H2 via duality', fixed2_dual, 'direct', fixed2_direct)
    assert fixed1 == fixed_expect and fixed2_dual == 0 == fixed2_direct
    # charged: H1(V) -> H2(V) entries allowed by weight
    B, C = list(V[1]), list(V[2])
    def match(cols, rows, allowed):
        mt = {}
        def aug(c, seen):
            for r in rows:
                if (r, c) in allowed and r not in seen:
                    seen.add(r)
                    if r not in mt or aug(mt[r], seen):
                        mt[r] = c; return True
            return False
        return sum(aug(c, set()) for c in cols)
    allowed = {(r, c) for r, v in enumerate(C) for c, u in enumerate(B)
               if char(u) == char(v) and tuple((a - b) % 3 for a, b in zip(wt(v), wt(u))) in span}
    out = {}
    for ch, name in ((0, 'L'), (2, 'Q'), (1, 'Qc')):
        cols = [c for c, u in enumerate(B) if char(u) == ch]
        cols_np = [c for c in cols if B[c][1] != 10]
        rows = [r for r, v in enumerate(C) if char(v) == ch]
        out[name] = (len(cols), len(rows), match(cols, rows, allowed), match(cols_np, rows, allowed))
    print('per sector (H1 cols, H2 rows, weight bound all cols, weight bound without summand-10 cols):', out)
    # first-order masses: class of a * p for each charged column
    from obstruction import Span
    a = {}
    from ambient import add
    for u, c in E[1][A[axis]].items():
        add(a, M.transfer(u, True), c)
    closed(M, a)
    lin = {}
    for c, u in enumerate(B):
        p = include(u)
        left, o = dec[2].reduce(M.retract(mul(a, p)), {})
        assert not left
        for v, x in o.items():
            lin[char(u), C.index(v), c] = x
    from sympy import Matrix
    ranks = {}
    for ch, name in ((0, 'L'), (2, 'Q'), (1, 'Qc')):
        rs = sorted({r for h, r, c in lin if h == ch}); cs = sorted({c for h, r, c in lin if h == ch})
        mat = Matrix(len(rs), len(cs), lambda i, j: lin.get((ch, rs[i], cs[j]), 0)) if rs else Matrix([])
        ranks[name] = mat.rank() if rs else 0
    print('first-order mass ranks', ranks)
    return out, ranks

if __name__ == '__main__':
    run('1110', 22, [19, 22])
    run('0111', 24, [21, 24])
