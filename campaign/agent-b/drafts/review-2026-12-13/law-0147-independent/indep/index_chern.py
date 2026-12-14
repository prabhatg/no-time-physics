"""Agent B, independent of Agent A's code: Euler number and chiral index of the Tian-Yau
complete intersection X~ in P3 x P3 cut out by bidegrees (3,0), (0,3), (1,1), and of the free Z3 quotient.
Uses only the adjunction formula for Chern classes; no cohomology solver is shared with Agent A."""
import sympy as s
H1, H2 = s.symbols('H1 H2')
def trunc(e, n=4):
    p = s.Poly(s.expand(e), H1, H2)
    return sum(c*H1**i*H2**j for (i, j), c in p.terms() if i+j <= n and i <= 3 and j <= 3)
num = (1+H1)**4*(1+H2)**4
den_inv = 1
for d in [3*H1, 3*H2, H1+H2]:
    den_inv = trunc(den_inv*sum((-d)**k for k in range(5)))
c = trunc(num*den_inv)
P = s.Poly(c, H1, H2)
cdeg = {k: sum(cf*H1**i*H2**j for (i, j), cf in P.terms() if i+j == k) for k in range(4)}
print('c1 =', cdeg[1], ' (Calabi-Yau needs 0)')
top = s.expand(cdeg[3]*3*H1*3*H2*(H1+H2))
chi_cover = s.Poly(top, H1, H2).coeff_monomial(H1**3*H2**3)
print('chi(cover) =', chi_cover)
print('chi(quotient) = chi/3 =', chi_cover/3, ' (free action divides chi by the group order)')
print('net families |chi|/2 =', abs(chi_cover/3)/2)
# degree checks
for name, cls in [('H1^3', H1**3), ('H1^2 H2', H1**2*H2), ('H1 H2^2', H1*H2**2), ('H2^3', H2**3)]:
    print('intersection', name, s.Poly(s.expand(cls*9*H1*H2*(H1+H2)), H1, H2).coeff_monomial(H1**3*H2**3))
print('c2.H1 =', s.Poly(s.expand(cdeg[2]*H1*9*H1*H2*(H1+H2)), H1, H2).coeff_monomial(H1**3*H2**3))
