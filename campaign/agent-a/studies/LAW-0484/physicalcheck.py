"""Independent finite checks. No empirical inputs. Python standard library only."""
from fractions import Fraction as F
from itertools import product
from cmath import exp
from math import pi, sqrt, log


def bound(m, h, f):
    t = h+(m-1)*f
    if t == 0 or t == m:
        return 1
    return 1+((m-1)*(h-f))**2/(t*(m-t))


def tight(m, d):
    # The Gram matrix of the normalized first d Fourier rows gives
    # all conditional recoil probabilities by Born's rule.
    out = []
    for delta in range(m):
        amp = sum(exp(2j*pi*delta*r/m) for r in range(d))/d
        out.append(abs(amp)**2)
    assert abs(out[0]-1) < 1e-12
    f = sum(out[1:])/(m-1)
    assert abs(f-(m-d)/(d*(m-1))) < 1e-12
    assert abs(bound(m, 1., f)-d) < 1e-9


for m in range(2, 33):
    for d in range(1, m+1):
        tight(m, d)
print("Matched quantum projectors saturate perfect-hit bound, M=2..32, D=1..M.")

# Exhaustive deterministic writer maps and reader functions for a bit.
m = 4
vectors = set()
for writer in product(range(2), repeat=m):
    for reader in product(range(2), repeat=2*m):
        hits = sum(reader[m*writer[j]+j] for j in range(m))
        other = sum(reader[m*writer[j]+k] for j in range(m) for k in range(m) if k != j)
        h, f = F(hits,m), F(other,m*(m-1))
        vectors.add((h,f))
        assert bound(m,h,f) <= 2
assert min(f for h,f in vectors if h==1) == F(1,3)
print("M=4, D=2, exhaustive classical maps", 2**(3*m), "distinct probability pairs", len(vectors))

# A same-label elastic scattering branch implemented as a permutation.
table = set()
for j,k,p,q in product(range(m),range(m),[-1,1],[-1,1]):
    u,v = (q,p) if j==k else (p,q)
    assert (u+v,u*u+v*v)==(p+q,p*p+q*q)
    table.add((j,k,u,v))
assert len(table) == m*m*4
print("Conditional momentum swap bijective and conserving for",len(table),"basis states.")

# Distinct full strings recoverable by a finite memory after extraction.
for m in range(1,9):
    for d in range(1,2**m+1):
        wins=sum((word%d)==word for word in range(2**m))
        assert wins==d
print("Fixed-space table saturates full-word recovery M=1..8, D=1..2^M.")

# Prospective IID sensitivity, Bonferroni over both one-sided errors.
delta = sqrt(log(40)/2/1024)
print("Design only, M=4, 1024 per class, perfect observed",
      "h_min=%.6f f_max=%.6f D_min=%.6f"%(1-delta, delta, bound(4,1-delta,delta)))
