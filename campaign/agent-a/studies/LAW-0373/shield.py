"""Conditional matter-speed transfer. GeV. Run python -B shield.py."""
from flint import arb as R, ctx

ctx.prec = 180
M = R("1.22e19")
cases = [("+", R(7), R("2.5e-20"), R("2.3e6")),
         ("-", R(5), R("2.59e-19"), R("1.42e6"))]


def transfer(r, p):
    if p == 2:
        return r*r*(1 - 2*r.log())
    return r*r + 2*(r**p - r*r)/(2 - p)


def result(margin):
    assert margin < 1 or margin > 1
    return margin.str(9) + (" pass" if margin < 1 else " fail")


def crossing(r, tol):
    if r*r > tol:
        return "floor failure"
    lo, hi = R(0), R(32)
    assert transfer(r, lo) > tol and transfer(r, hi) < tol
    while hi - lo > R("1e-11"):
        x = (lo + hi)/2
        fx = transfer(r, x)
        assert fx > tol or fx < tol
        if fx > tol:
            lo = x
        else:
            hi = x
    assert transfer(r, lo) > tol and transfer(r, hi) < tol
    return lo.union(hi).str(13)


for sign, n, B, E in cases:
    raw = n*R("1e-5")/(48*R.pi())
    tol = B/raw
    print(sign, "absolute input", raw.str(9), "transfer ceiling", tol.str(9))
    print("exit in GeV, p, single source / ceiling, continuous / ceiling")
    for mu in ["1e7", "1e10", "1e12"]:
        r = R(mu)/M
        assert transfer(r, 0).contains(1)
        assert transfer(r, 1).overlaps(2*r - r*r)
        last = R(2)
        for power in ["0", "0.70", "1", "1.2", "1.5", "2"]:
            p = R(power)
            f = transfer(r, p)
            assert last > f and f > r*r
            if p > 0:
                assert f > r**p
            print(mu, power, result(r**p/tol), result(f/tol))
            last = f
        print("critical p", crossing(r, tol))
    print("soft scale in GeV, paired / ceiling, 1e-10 unpaired / ceiling")
    for mu in ["1e3", "2.8e5", "1e10", "1e12"]:
        r = R(mu)/M
        paired = r*r + 2*r*r*(1/r).log()
        assert paired.overlaps(transfer(r, 2))
        eta = R("1e-10")
        mixed = (1-eta)*paired + eta
        assert mixed > tol and mixed > paired
        print(mu, result(paired/tol), result(mixed/tol))
    bmax = (B*M/(2*E))**2/raw
    optimum = M*(bmax*(E/M)**2/raw)**R("0.25")
    assert E < optimum and optimum < M
    assert (raw*(optimum/M)**2 + bmax*(E/optimum)**2).overlaps(B)
    assert bmax < 1
    print("necessary b ceiling", bmax.str(9), "b=1 lower bound / cut",
          result(1/bmax.sqrt()))
