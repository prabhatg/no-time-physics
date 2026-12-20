"""LAW-0353. Run python soft.py with python-flint 0.8.0. No external data."""
from fractions import Fraction as Q
from flint import arb, ctx

ctx.dps = 140
pi = arb.pi()


def number(q):
    return arb(q.numerator) / q.denominator


def show(x):
    if x.is_zero():
        return "0"
    assert x.rel_accuracy_bits() > 140, x
    return "%.10g" % float(x)


def ledger(ns, nw, nv, xi):
    # real scalars, Weyl fields and gauge vectors including ghosts
    return ns - 2*nw + 2*nv, ns*(1-6*xi) + nw - 4*nv


def moments(groups):
    return [sum(Q(ledger(*row, 0)[0])*r**j for r, row in groups.items())
            for j in range(4)]


def evaluate(groups, xi, h):
    c = v = c0 = 0
    for r, row in groups.items():
        vi, ci = ledger(*row, xi)
        c0 += ci
        x = number(r) * h
        j, i = (x.expint(2), x.expint(3)) if r else (arb(1), arb(1)/2)
        c += number(ci)*j
        v += vi*i
    c0 = number(c0)
    # Group first so every exactly balanced mass contributes exact zero.
    return c, c-c0, v


# r = mass^2 / (1 TeV)^2. No electroweak vacuum expectation value.
spectra = {
    "exact": {0: (98, 61, 12)},
    "common": {0: (0, 49, 12), 1: (98, 12, 0)},
    "heavier": {0: (0, 49, 12), 1: (98, 0, 0), 5: (0, 12, 0)},
    "S2": {0: (0, 49, 12), 1: (98, 0, 0), Q(49,12): (0, 12, 0)},
    "S24": {0: (82, 49, 12), 1: (0, 8, 0), 3: (16, 0, 0), 4: (0, 4, 0)},
    "cross": {0: (74, 49, 12), 1: (24, 12, 0)},
    "mu": {0: (0, 45, 12), 1: (98, 16, 0)},
}

if __name__ == "__main__":
    assert ledger(2, 1, 0, 0) == (0, 3)
    assert ledger(0, 1, 1, 0) == (0, -3)
    for extra in (0, 3):
        n = (6+3+3+2+1)*3 + 2*2 + extra
        row = (2*n, n+12, 12)
        v, c0 = ledger(*row, 0)
        _, c1 = ledger(*row, 1)
        assert (v, c0, c1-c0) == (0, 111+3*extra, -588-12*extra)
        print("singlets", extra, "V C(0) slope C(1/6)", v, c0, c1-c0,
              ledger(*row, Q(1,6))[1])

    print("case r:V(r) | Str(1,r,r^2,r^3)")
    for name, groups in spectra.items():
        assert tuple(map(sum, zip(*groups.values()))) == (98, 61, 12)
        s = moments(groups)
        print(name, *(f"{r}:{ledger(*g,0)[0]}" for r,g in groups.items()), "|", *s)
        assert s[0] == 0
    assert moments(spectra["S24"]) == [0, 0, 0, -96]
    assert moments(spectra["S2"])[1] == 0

    # Same sharp proper-time cut for every row, fixed at exact xi=1/6.
    h = 13/(12*pi)*(arb(1000)/arb("1.220890e19"))**2
    print("h", show(h))
    print("xi case C* deltaC V* rhoGind^2")
    for xi in (0, Q(1,6)):
        for name, groups in spectra.items():
            c, d, v = evaluate(groups, xi, h)
            assert c > 0
            assert (v.is_zero() if name in ("exact", "cross")
                    else v > 0 if name in ("heavier","S24") else v < 0)
            # Check the independent small-x expansion through the log.
            approx = -number(moments(groups)[1])*h
            for r, row in groups.items():
                if r:
                    x = number(r)*h
                    approx += ledger(*row, xi)[0]*x*x*(arb("1.5")-arb.const_euler()-x.log())/2
            assert abs(v-approx) < 1000*h**3
            print(xi, name, *map(show, (c,d,v,-9*v/(2*c*c))))
    print("mu, xi=1/6: h C* V*")
    for t in ("0.1", "0.5", "1", "2"):
        c, d, v = evaluate(spectra["mu"], Q(1,6), arb(t))
        assert (c > 0 if arb(t) < 1 else c < 0)
        print(t, show(c), show(v))

    # Open uniform path. Modes j have x_j = 2-2cos(pi*j/n) in units k.
    print("n sumDeltaX^2 | B(mu^2/k=1/2,1,2) | deltaV2/(lambda^2 k^2) at 1")
    for n in (3,4,5,8):
        modes = [(2-2*(pi*j/n).cos(),
                  -4*(1 if j == 0 else 2)*(-1)**j*(pi*j/(2*n)).cos()**2/n)
                 for j in range(n)]
        for j in range(n):
            moment = sum(d*x**j for x,d in modes)
            assert moment.contains(0 if j < n-1 else -4*(-1)**j)
        def bracket(a):
            total = 0
            for x,d in modes[1:]:
                u = (x/a).log()
                total += d*x*x*(-u*u/2 + 2*u - arb("2.5") - pi*pi/6)
            return total
        vals = [bracket(a) for a in (arb(1)/2,1,2)]
        if n == 3:
            l = arb(3).log()
            assert vals[1].overlaps(10+2*pi*pi/3-12*l+3*l*l)
        assert vals[0] < vals[1] or vals[0] > vals[1]
        print(n, -4 if n == 3 else 0, "|", *map(show, vals), "|",
              show(2*vals[1]/(16*pi*pi)**2))
