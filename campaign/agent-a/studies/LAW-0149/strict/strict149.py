"""Shape second jets on 0111, a16. Run with the LAW-0147 audit on PYTHONPATH."""
from itertools import combinations_with_replacement
from variation import Base, combine
from obstruction import closed, mul, add, Q, cech

B = Base("0111")
A, U = B.A, B.pars
a = A[16]
closed(B.M, a)
assert not mul(a, a)


def T(v):
    r = mul(a, v)
    add(r, mul(v, a))
    return r


def lift(rhs, seeds):
    """Solve (d+tT)w = rhs. Seeds give chosen homogeneous terms by t degree."""
    w = {}
    for k in range(-2, 4):
        r = rhs.get(k, {}).copy()
        add(r, T(w.get(k-1, {})), -1)
        w[k] = B.solve(r)
        add(w[k], seeds.get(k, {}))
        check = cech(w[k])
        add(check, B.M.delta(w[k]))
        add(check, T(w.get(k-1, {})))
        assert check == rhs.get(k, {})
    assert not T(w[3]) and set(rhs) <= set(w)
    return {k:c for k,c in w.items() if c}


def lengths(w):
    return {k:len(c) for k,c in w.items()}


def source(x, y):
    rhs = {i:{} for i in range(-2, 3)}
    for X, Y in ([(x,y)] if x == y else [(x,y),(y,x)]):
        for i, l in v[Y].items():
            add(rhs[i], U[X].delta(l), -1)
            for j, r in v[X].items():
                add(rhs[i+j], mul(l, r), -1)
    return rhs


seeds = {
    'X0': {0:combine([A[3], A[5]], [Q(-1,3)]*2)},
    'Y0': {0:combine([A[9], A[11]], [Q(-1,3)]*2)},
    'b01': {0:combine([A[1]], [2])},
    'b00': {-1:combine([A[23]], [-1])},
}
v = {}
for x in U:
    v[x] = lift({1:combine([U[x].delta(a)], [-1])}, seeds.get(x, {}))
    assert set(v[x]) <= {-1,0,1}
    print('first', x, lengths(v[x]))
poles = [('b00','b22'), ('b00','b33'), ('b01','b10')]
for x, y in combinations_with_replacement(U, 2):
    rhs = source(x, y)
    seed = {-1:A[23]} if (x,y) in poles else {}
    w = lift(rhs, seed)
    print('second', x, y, lengths(w))
    if {x,y} <= {'X0','Y0'}:
        assert not w and not any(rhs.values())
    if (x,y) == ('b01','b10'):
        assert w[-1] == A[23] and not combine([w[-1],v['b00'][-1]], [1,1])
print('9 velocities, 45 quadratic coefficients checked including the last t tail')
