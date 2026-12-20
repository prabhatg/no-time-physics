"""Anonymous two-chain reconstruction. Only raw_read receives the shuffled order."""
from collections import Counter
from math import log, log10
import numpy as np
from scipy.stats import binomtest
from scipy.sparse.csgraph import breadth_first_order
from scipy.sparse import csr_matrix

d = 1 / 64
end = 1.25
n = 2048


def raw_read(order):
    # Directed transitive relation given, never a coordinate or a worldline tag.
    G = ~(order | order.T)
    np.fill_diagonal(G, False)
    rows, cols = G.nonzero()
    todo, parent = breadth_first_order(csr_matrix(G), 0)
    if len(todo) != len(G):
        return "disconnected", None, []
    color = np.zeros(len(G), dtype=np.int8)
    for i in todo[1:]:
        color[i] = 1-color[parent[i]]
    if np.any(color[rows] == color[cols]):
        return "odd-cycle", None, []
    rank = order.sum(axis=0)
    minima = np.flatnonzero(rank == 0)
    if len(minima) != 2:
        return "minima", color, []
    degree = G[minima].sum(axis=1)
    if degree[0] == degree[1]:
        return "tie", color, []
    hops = [minima[np.argmax(degree)]]
    for _ in range(66):
        k = hops[-1]
        dest = np.flatnonzero(order[k] & (color != color[k]))
        if not len(dest):
            return "cutoff", color, hops
        # Predecessor counts strictly increase along the opposite chain.
        hops.append(dest[rank[dest].argmin()])
    return "complete", color, hops


def raw_tests():
    rng = np.random.default_rng(366774)
    for bulk in [False, True]:
        result, checked, steps = Counter(), 0, 0
        # Reset so the same pair is searched with and without contamination.
        rng = np.random.default_rng(366774)
        for _ in range(256):
            x = np.repeat([0., d], rng.poisson(512*end, size=2))
            t = rng.uniform(0, end, len(x))
            idx = rng.permutation(len(x))
            x, t = x[idx], t[idx]
            if bulk:
                x, t = np.r_[x, d/2], np.r_[t, .5]
                # Deterministic relocation within a randomly labelled array.
                k = int(t[0]*len(t)/end)
                x[[k, -1]] = x[[-1, k]]
                t[[k, -1]] = t[[-1, k]]
            order = t[None, :] - t[:, None] >= np.abs(x[None, :] - x[:, None])
            np.fill_diagonal(order, False)
            status, color, hops = raw_read(order)
            result[status] += 1
            if color is not None:
                if bulk:
                    result["false_pair"] += 1
                    continue
                assert np.array_equal(color != color[0], x != x[0])
                checked += 1
                for i, j in zip(hops, hops[1:]):
                    assert t[j] == t[(x != x[i]) & (t >= t[i] + d)].min()
                    steps += 1
        print("raw bulk", bulk, sorted(result.items()), "verified pairs", checked, "hops", steps)


def report(name, mask):
    k = int(mask.sum())
    ci = binomtest(k, n).proportion_ci(.99)
    print(name, k, n-k, "%.7f %.7f" % (ci.low, ci.high))


def compressed(p, r, rng):
    def F(t):
        return ((1+t)**(p+1)-1)/(p+1)

    def next_hit(t):
        return ((1+t)**(p+1)+(p+1)*rng.exponential(size=t.shape)/r)**(1/(p+1))-1

    first = next_hit(np.zeros((n, 2)))
    two = (first.max(1) <= end) & (np.abs(first[:, 0]-first[:, 1]) < d)
    # Entry i counts opposite-chain points through the light cone of minimum i.
    # Use extensions past end for sampling only. Censored launches cannot pass.
    mu = r*(F(first+d)-F(first[:, ::-1]))
    degree = 1+rng.poisson(np.maximum(0, mu))
    untied = degree[:, 0] != degree[:, 1]
    source = first[np.arange(n), degree.argmax(1)]
    # Next on recipient is beyond the already sampled initial degree window.
    # After first return both initial windows are behind us.
    start = next_hit(next_hit(source+d)+d)
    t = start
    C, dt = [], []
    for _ in range(32):
        b = next_hit(t+d)
        a = next_hit(b+d)
        # A is empty from b+d through just before a. Count the receipt once.
        C.append(1+rng.poisson(r*(F(b+d)-F(t))))
        dt.append(a-t)
        t = a
    C = np.array(C).T
    tick = abs(np.array(dt)/(2*d)-1).max(0)
    init = (3*C[:, 0]-C[:, 1])/2
    ok = two & untied & (t <= end) & (init > 0)
    T = C.mean(1)/np.where(init > 0, init, 1)
    R = C[:, :16].sum(1)/(2*C.sum(1))
    span = F(t)-F(start)
    duration = abs(T*(1+start)**p*(t-start)/span-1)
    radar = abs(R*2*span/(F(start+.5)-F(start))-1)
    print("p", p, "r", r, "mean events %.3f" % (2*r*F(end)),
          "log10 connectivity miss upper %.6f" % (log10(320)-r*d/(2*log(10))))
    print("lost minima tie cutoff calibration", int((~two).sum()),
          int((two & ~untied).sum()), int((two & untied & (t > end)).sum()),
          int((two & untied & (t <= end) & (init <= 0)).sum()))
    for name, e in [("tick", tick), ("duration", duration), ("radar", radar)]:
        report(name, ok & (e < .01))
        print("resolved rms %.8g" % np.sqrt(np.mean(e[ok]**2)))
    report("joint", ok & (tick < .01) & (duration < .01) & (radar < .01))
    # Exploratory only. Range to actual first reflector, at ideal prompt
    # turnaround versus actual replies, with no changes to the primary draws.
    near = C[:, 0]/(2*C.sum(1))
    for label, delta in [("prompt", 2*d), ("actual", dt[0])]:
        error = abs(near*2*span/(F(start+delta)-F(start))-1)
        report("extra_first_"+label, ok & (error < .01))


if __name__ == "__main__":
    raw_tests()
    gen = np.random.default_rng(366773)
    for power in range(3):
        for rate in (10**4, 10**7):
            compressed(power, rate, gen)
