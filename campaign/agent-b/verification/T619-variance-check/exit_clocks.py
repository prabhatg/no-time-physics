#!/usr/bin/env python3
"""Agent B · independent check of T619 (LAW-0056): variance of two first-exit clocks, and what a drift changes.  No count.
Exact rationals, standard library only; reads none of Agent A's code.  Usage: python3 exit_clocks.py > output.txt
A state is (site, incoming heading).  A move goes out with probability p_out(site) away from the origin side chosen by
`p` (probability of a step to the right); absorption at +m and -m.  First and second moments of an accumulated reward
are solved as linear systems."""
import math
from fractions import Fraction as F

def solve(Amat, b):
    n = len(b); M = [row[:] + [bi] for row, bi in zip(Amat, b)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != 0); M[c], M[piv] = M[piv], M[c]; pv = M[c][c]; M[c] = [v / pv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                fac = M[r][c]; M[r] = [a - fac * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]

def moments(m, reward, p=F(1, 2), site_p=None, start=(0, 0)):
    """mean and variance, from the start state, of the summed reward(h, u) up to first exit at +-m.  start (0, 0) has no heading."""
    states = [(0, 0)] + [(x, h) for x in range(-m + 1, m) for h in (1, -1)]; idx = {s: i for i, s in enumerate(states)}; n = len(states)
    def pr(x): return (site_p or {}).get(x, p)
    A1 = [[F(0)] * n for _ in range(n)]; b1 = [F(0)] * n; trans = []
    for s in states:
        x, h = s; i = idx[s]; A1[i][i] = F(1); row = []
        for u, q in ((1, pr(x)), (-1, 1 - pr(x))):
            r = reward(h, u); nx = x + u; b1[i] += q * r
            j = None if abs(nx) == m else idx[(nx, u)]
            if j is not None: A1[i][j] -= q
            row.append((q, r, j))
        trans.append(row)
    M1 = solve(A1, b1); b2 = [sum(q * (r * r + (2 * r * M1[j] if j is not None else 0)) for q, r, j in row) for row in trans]
    M2 = solve(A1, b2); k = idx[start]; return M1[k], M2[k] - M1[k] ** 2

count = lambda h, u: 1
rev = lambda h, u: 4 - 4 * h * u          # the reversal counter's reward: 8 on a reversal, 0 otherwise

print("1. the two variances of T619, by an independent exact solve (A: moves to exit at +-L plus an independent motor of variance 4 per move; B: reversal reward on a rail of half-length L/2)")
okA = okB = True
for L in (2, 4, 6, 8, 10, 12):
    mT, vT = moments(L, count); vA = vT + 4 * mT; mB, vB = moments(L // 2, rev, start=(0, 1)); m = L // 2; vB0 = moments(m, rev)[1]; conv = (conv if L > 2 else set()) | {vB - vB0}
    fA = F(2 * L ** 4 + 10 * L ** 2, 3); fB = F(32 * m ** 4 + 208 * m ** 2, 3) - 64 * m
    okA &= (mT == L * L and vA == fA); okB &= (mB == L * L and vB == fB)
    print("   L=%2d  mean A=%s B=%s  varA=%s  varB=%s  relative rms difference=%.8f" % (L, mT, mB, vA, vB, math.sqrt((vA + vB)) / (L * L)))
print("   both closed forms hold exactly at every size:", okA and okB, "; limit 2/sqrt(3) = %.8f" % (2 / math.sqrt(3)))
print("   convention: the closed form for B needs a heading already present at the start (first reward 0 or 8).  With no heading at the start (first reward 4) the variance is smaller by", sorted(str(c) for c in conv), "at every size")
print("   of the limit 4/3: 2/3 is the first-exit time of an unbiased walk for each device; neither the motor noise nor the reversal rule contributes at large L")

print("2. the same counter with a drift: probability p of a step to the right, exits at +-m")
for p in (F(1, 2), F(11, 20), F(3, 5), F(7, 10), F(9, 10)):
    line = "   p=%-5s" % p
    for m in (4, 8, 16, 32):
        mu, v = moments(m, count, p); rel = v / mu ** 2
        if p == F(1, 2): line += "  m=%d: rel var %.4f" % (m, rel)
        else:
            sig = m * math.log(p / (1 - p))    # entropy produced by m net steps, in units of k
            line += "  m=%d: rel var %.4f (x entropy = %.3f)" % (m, rel, float(rel) * sig)
    print(line)
print("   large-size value of (relative variance) x (entropy of m net steps), 4pq ln(p/q)/(p-q):", ", ".join("p=%s: %.3f" % (p, float(4 * p * (1 - p)) * math.log(p / (1 - p)) / float(2 * p - 1)) for p in (F(11, 20), F(3, 5), F(7, 10), F(9, 10))))
print("   unbiased: relative variance stays near 2/3 at every size.  With a drift it falls as 1/m.  The product with the entropy produced is 2 for a weak drift and LESS than 2 for a strong one:")
print("   a walk in discrete steps is sharper than the bound of 2 that holds for continuous-time jump processes, so that bound cannot be carried over to a stepped device without change")

print("3. do readings add along a joined route?  mean count to exit for half-length m, and the ratio mean(2m)/mean(m)")
for p in (F(1, 2), F(7, 10)):
    vals = [moments(m, count, p)[0] for m in (4, 8, 16, 32)]
    print("   p=%-5s means %s  ratios %s" % (p, [str(v) if v.denominator == 1 else "%.3f" % v for v in vals], ["%.3f" % (vals[i + 1] / vals[i]) for i in range(3)]))
print("   unbiased: the reading quadruples when the route doubles (it is not additive).  With a drift the ratio tends to 2: readings add")

print("4. a changed outer layer: at the two outermost interior sites the outward step has probability 3/4")
for p in (F(1, 2), F(7, 10)):
    line = "   p=%-5s" % p
    for m in (4, 8, 16, 32):
        base = moments(m, count, p)[0]; sp = {m - 1: F(3, 4), -(m - 1): F(1, 4)}; ch = moments(m, count, p, sp)[0]
        line += "  m=%d: %+.2f%%" % (m, 100 * float(ch / base - 1))
    print(line)
print("   the relative effect of one boundary layer falls with size in both cases, and is several times smaller with a drift")
