"""Independent amplitude and Fourier checks. Python 3, standard library."""
from cmath import exp, pi
from fractions import Fraction
from itertools import permutations
from math import sqrt

X = ((0, 1), (1, 0))
H = ((1/sqrt(2), 1/sqrt(2)), (1/sqrt(2), -1/sqrt(2)))
Y = ((1/sqrt(2), 1j/sqrt(2)), (1j/sqrt(2), 1/sqrt(2)))

def gate(s, U, z=None, top=None):
    # Dictionary amplitudes on ancilla, probe, rung. z provided means classical.
    out = {}
    for (a, j, r), amp in s.items():
        for i in (0, 1):
            k = j-i
            if z is not None:
                t, b = (a, i, r), U[i][j]*z**k
            elif top is not None and r+j in (0, top+1):
                t, b = (a, i, r), int(i == j)
            else:
                t, b = (a, i, r+k), U[i][j]
            if b:
                out[t] = out.get(t, 0) + b*amp
    return out

def norm(s):
    return sum(abs(v)**2 for v in s.values())

def adaptive(z=None):
    # Entangled input. Read a branch and feed it forward without renormalization.
    src = {4: 1/sqrt(2), 5: 1j/sqrt(2)} if z is None else {0: 1}
    s = {(a, a, r): v/sqrt(2) for a in (0, 1) for r, v in src.items()}
    s = gate(gate(s, H, z), Y, 1)
    probs = {}
    for m in (0, 1):
        branch = {k:v for k,v in s.items() if k[1] == m}
        t = gate(gate(branch, (H, Y)[m], z), H, 1)
        for a in (0, 1):
            for i in (0, 1):
                probs[m, a, i] = norm({k:v for k,v in t.items() if k[:2] == (a, i)})
    return probs

direct = adaptive()
avg = dict.fromkeys(direct, 0.)
for j in range(16):
    z = exp(2j*pi*j/16)
    for k, p in adaptive(z).items():
        avg[k] += abs(1+1j*z)**2*p/32
assert abs(sum(direct.values())-1) < 1e-12
assert max(abs(avg[k]-v) for k, v in direct.items()) < 1e-12
print("adaptive records matched", len(direct), "tolerance 1e-12")

def edge(first, top):
    s = {(0, 0, r): 1/sqrt(2) for r in (1, 2)}
    if first:
        s = gate(s, X, top=top)
        s = {(j, 0, r): v for (_, j, r), v in s.items()}
    s = gate(s, H, top=top)
    return norm({k:v for k,v in s.items() if k[1] == 1})

for first, top, target in [(False, 3, .5), (True, 3, .25), (True, None, .5)]:
    assert abs(edge(first, top)-target) < 1e-12
    print("X prefix", first, "top", top, "excitation", target)

q = Fraction(1, 2)
for n in range(2, 9):
    gaps = [abs(p.index(0)-p.index(1)) for p in permutations(range(n))]
    c = sum(q**g for g in gaps)/len(gaps)
    assert c == 2*sum((n-d)*q**d for d in range(1, n))/(n*(n-1))
    assert c == (2*n-4+4*q**n)/(n*(n-1))
    print("outputs", n, "pair", c)
