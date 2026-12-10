"""LAW-0042. Exact all-four-load audit conditional on B admission.

The input is P_sym(B) ⊗ I_32 divided by 5*32, where P_sym averages the 24
permutations of the B slots. The readout operator for a bit is (I ± swap)/2.
For storage U and a branch K, evaluate M = U⁻¹ K U. The branch probability
is tr(M P_sym M†)/160 and the joint recovery mass is tr(P_sym M P_sym M†)/160.
All traces count binary strings fixed by permutations. No density matrices.
"""
import csv
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path

# Slots 0..3 are B, 4..7 are S and 8 is E. The tuple gives old → new site.
I = tuple(range(9))
GROUP = tuple(p + I[4:] for p in permutations(I[:4]))
PAIRS = {'W': (4, 7), 'V': (4, 3), 'D': (5, 3)}
POLICIES = ('none','W','V','WV','VW','WD')

def compose(a,b):
    return tuple(a[i] for i in b)

def inverse(a):
    return tuple(a.index(i) for i in I)

def exchange(i,j):
    p = list(I)
    p[i],p[j] = p[j],p[i]
    return tuple(p)

def trace(a):
    # A fixed binary word has one freely chosen bit per cycle.
    seen = set()
    count = 1
    for i in I:
        if i not in seen:
            count *= 2
            while i not in seen:
                seen.add(i)
                i = a[i]
    return count

def branch(fault,word,bits):
    u = I
    for i in range(3 if fault == 'slip' else 4):
        u = compose(exchange(i,i+4),u)
    if fault == 'damage':
        u = compose(exchange(7,8),u)
    paths = [(1,I)]
    for label,bit in zip(word,bits):
        t = exchange(*PAIRS[label])
        paths += [(s*(-1 if bit == '1' else 1),compose(t,p)) for s,p in paths]
    terms = [(s,compose(inverse(u),compose(p,u))) for s,p in paths]
    mass = recovery = 0
    for (a,l),(b,r) in product(terms,repeat=2):
        r_inv = inverse(r)
        for p in GROUP:
            x = compose(l,compose(p,r_inv))
            mass += a*b*trace(x)
            recovery += a*b*sum(trace(compose(q,x)) for q in GROUP)
    denom = 5*32*len(GROUP)*4**len(word)
    return Q(mass,denom), Q(recovery,denom*len(GROUP))

def audit():
    expected = {}
    for fault,policy in product(('intact','slip','damage'),POLICIES):
        word = '' if policy == 'none' else policy
        total = 0
        for bit_tuple in product('01',repeat=len(word)):
            bits = ''.join(bit_tuple)
            mass,rec = branch(fault,word,bits)
            assert 0 <= rec <= mass <= 1
            total += mass
            expected[fault,policy,bits] = (mass,rec)
        assert total == 1
    n = len(expected)
    with Path(__file__).with_name('branches.csv').open(newline='') as f:
        for row in csv.DictReader(f):
            if row['policy'] not in POLICIES:
                continue
            key = row['fault'],row['policy'],row['outcomes']
            result = Q(row['mass']),Q(row['recovered'])
            exact = expected.pop(key)
            assert exact == result, (key, exact, result)
    assert not expected, expected
    print(f'Permutation audit passed: {n} branches, including all zero weights, exact joint recovery and normalization.')

if __name__ == '__main__':
    audit()
