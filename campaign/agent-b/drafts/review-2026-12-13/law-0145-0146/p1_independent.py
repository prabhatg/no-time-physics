"""Agent B independent checks for LAW-0145/0146 (no Agent A code imported).
(a) characters of H^{1,1}, H^{2,1} on the Tian-Yau cover from Lefschetz alone, and the Wilson projection
(b) the 24x24 primitive cross map R1(S)xR2(T) -> R2(S)xR3(T), multiplication by sum f_i x_i y_i,
    R = Q[x0..x3]/(x_i^2); symbolic determinant and rank at special coefficients
(c) one-loop SU(3)^3 coefficients from leftover pairs
"""
import itertools as it, sympy as s
# (a) Lefschetz: free Z3 action, each cubic surface has 3 fixed points
trH2_surface = 3 - 2            # chi(S^g) = 1 + tr H^2 + 1
def chars(dim, tr):             # pattern (a,b,b) with a + 2b = dim, a - b = tr
    b = (dim - tr) // 3; return (dim - 2*b, b, b)
h11 = tuple(2*v for v in chars(7, trH2_surface))
tr11 = h11[0] - h11[1]
# tr on H^3 = chi(X^g)=0 balance: 1 + 2 tr11 + 1 - tr H^3 = 0 ; H^3 = H30+H03 (invariant) + H21 + H12
trH3 = 2 + 2*tr11; tr21 = (trH3 - 2)//2
h21 = chars(23, tr21)
print('H11 characters', h11, 'H21 characters', h21, 'chi/3 =', (2*(sum(h11)-sum(h21)))//3)
gauge = {'L':0, 'Q':1, 'Qc':2}
for name, e in gauge.items():
    keep = (-e) % 3
    print(f'{name}: copies {h21[keep]}, conjugates {h11[keep]}, net {h21[keep]-h11[keep]}')
# (b) primitive cross map
f = s.symbols('f0:4')
def mons(d): return [frozenset(c) for c in it.combinations(range(4), d)]
src = [(a, b) for a in mons(1) for b in mons(2)]
tgt = [(a, b) for a in mons(2) for b in mons(3)]
idx = {t: n for n, t in enumerate(tgt)}
def mat(fv):
    M = s.zeros(24, 24)
    for j, (a, b) in enumerate(src):
        for i in range(4):
            if i in a or i in b: continue
            M[idx[(a | {i}, b | {i})], j] += fv[i]
    return M
d = s.factor(mat(f).det())
print('det =', d)
for fv in [(1,1,1,1),(2,2,1,1),(1,1,1,0),(0,1,1,1)]:
    print('coeffs', fv, 'rank', mat(fv).rank())
# (c) one-loop coefficients, b = -9 + sum T ; 3 chiral families cancel -9
def b(pL, pQ, pQc): return (3*(pQ+pQc), 3*(pL+pQ), 3*(pL+pQc))
for p in [(4,4,4),(0,0,0),(1,2,2),(6,4,4)]:
    print('leftover pairs', p, 'b (C,L,R) =', b(*p))
# explicit cross-check of the formula: each bifundamental is 3 fundamentals at each node (T=1/2)
