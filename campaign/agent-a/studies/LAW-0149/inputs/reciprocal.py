"""Verify Laurent lifts, then contract their poles against all nine shape derivatives.

Run from the audit directory with PYTHONPATH=. python reciprocal.py
"""
from variation import Base, combine
from obstruction import mul, add, closed, Q
from physics.fterms import dual_vector


def check(base, ids, coeff, diagonal, expected):
    a = combine([base.A[i] for i in ids], [1]*len(ids))
    pole = combine([base.A[j] for j in coeff], coeff.values())
    closed(base.M, a)
    closed(base.M, pole)
    assert not mul(a, a)

    def T(x):
        y = mul(a, x)
        add(y, mul(x, a))
        return y

    sources = {name: op.delta(a) for name, op in base.pars.items()}
    dual = dual_vector(pole)
    contractions = {}
    for name, s in sources.items():
        closed(base.M, s)
        # All sources and a itself act from the x block into the complementary block.
        assert not mul(a, s) and not mul(s, a)
        value = sum(v*s.get(k, 0) for k, v in dual.items())
        if value:
            contractions[name] = value
    print('branch', ids, 'pole', coeff, 'contractions', contractions)
    assert contractions == {diagonal: expected}

    # v = pole/t - v0 - t*p1 + t^2*p2 - ... solves
    # (d + t*T)v = -t*source. Each solve checks d(primitive) on cochains.
    v0 = base.solve(T(pole))
    rhs = sources[diagonal].copy()
    add(rhs, T(v0), -1)
    tails = {}
    for n in range(1, 7):
        p = base.solve(rhs)
        rhs = T(p)
        print('degree', n, 'primitive length', len(p), 'tail', len(rhs))
        tails[n] = rhs
        if not rhs:
            break
    if diagonal == "b33":
        assert tails[6] == tails[3] and tails[3]
        print("1110 tail at 6 equals tail at 3")
    else:
        assert not rhs


if __name__ == '__main__':
    B = Base('0111')
    check(B, [16], {23: -1}, 'b00', 2)
    check(B, [12, 13, 16, 17], {1: 6, 9: Q(-7, 2), 23: -1}, 'b00', 2)
    check(Base('1110'), [12, 13, 15, 16], {20: Q(-12, 13), 22: Q(-2, 13)}, 'b33', Q(24, 13))
