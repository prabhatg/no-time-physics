"""Which symmetry-breaking lower coefficients could feed the order-six obstruction rows at all?
Grade the 26 invariant H1 classes at 0111 by characters of G0 (the enlarged phase group on
which a16 and a24 have equal weight). The Kuranishi map is G0-equivariant, so a term with inputs
of characters c1..ck can reach the residual rows only if c1+..+ck == 6*alpha."""
from itertools import product, combinations_with_replacement
from mixed import Base, wt
base = Base('0111')
H = []
for w in base.A:
    t, = set(map(wt, w)); H.append(t)
G0 = [g for g in product(range(3), repeat=5) if sum((a - b) * c for a, b, c in zip(H[16], H[24], g)) % 3 == 0]
# pick a basis of G0
basis = []
def span(B):
    S = {(0,)*5}
    for b in B:
        S = {tuple((x + k*y) % 3 for x, y in zip(s, b)) for s in S for k in range(3)}
    return S
for g in G0:
    if g not in span(basis): basis.append(g)
print('G0 rank', len(basis))
ch = lambda w: tuple(sum(a*b for a, b in zip(w, g)) % 3 for g in basis)
C = [ch(w) for w in H]
al = C[16]; assert C[21] == C[24] == al
mul = lambda n, c: tuple(n*x % 3 for x in c)
addc = lambda *cs: tuple(sum(x) % 3 for x in zip(*cs))
print('alpha', al)
for n in range(1, 7):
    print('classes of character', n, '* alpha:', [i for i, c in enumerate(C) if c == mul(n, al)])
target = mul(6, al)
# terms at order 6 involving b2 (order-2 coefficient) and b3, b4 with leading a
terms = {'D2P3(a)[b2,b3]': (1, [2, 3]), 'D3P3[b2,b2,b2]': (0, [2, 2, 2]), 'D2P4(a)[b2,b2]': (2, [2, 2]),
         'DP4(a)[b3]': (3, [3]), 'DP5(a)[b2]': (4, [2]), 'J b4': (0, [4])}
cls = sorted(set(C))
for name, (na, orders) in terms.items():
    hits = []
    for combo in product(cls, repeat=len(orders)):
        if addc(mul(na, al), *combo) == target:
            hits.append(combo)
    # report whether any combination uses at least one symmetry-breaking input (character != order*alpha)
    breaking = [cb for cb in hits if any(c != mul(o, al) for c, o in zip(cb, orders))]
    print(name, 'input-character combinations reaching the rows:', len(hits), 'of which symmetry-breaking:', len(breaking))
