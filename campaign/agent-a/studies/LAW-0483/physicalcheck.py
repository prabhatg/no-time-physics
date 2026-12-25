"""Independent finite-spin checks. No data, no imported model or random numbers."""
from fractions import Fraction
from math import comb, sqrt


def multiplicity(m, ell):
    """Spin ell in 2m spin halves by counting weights."""
    return comb(2*m, m+ell) - comb(2*m, m+ell+1)


def eigen(m, ell):
    return Fraction(multiplicity(m, ell), (2*ell+1)*multiplicity(m, 0))


def moment(m, ell):
    """Legendre moment of the pushed-forward direction law."""
    return sum(Fraction((-1)**(ell-k)*comb(ell, k)*comb(ell+k, k)*(m+1), m+k+1)
               for k in range(ell+1))


def triplet(m):
    eta, q = eigen(m, 1), eigen(m, 2)
    b = (1-q)/3
    assert eta+b <= 1 and b >= 0 and eta >= q
    root2 = 2*eta**2*(eta**2+4*b**2)
    return root2 > (1-b*b)**2, max(2, 2*(sqrt(root2)+b*b))


for m in range(1, 65):
    assert sum((2*k+1)*multiplicity(m, k) for k in range(m+1)) == 4**m
    for ell in range(m+3):
        assert moment(m, ell) == eigen(m, ell)
    for twice_j in range(1, 65):
        assert (eigen(m, 1) <= Fraction(twice_j, twice_j+2)) == (m <= twice_j)
    assert triplet(m)[0] == (m >= 8)
print('M=1..64, ranks 0..M+2. Weight counts and sphere moments agree.')
print('2J=1..64. Choi spin witness flags M>2J. Triplet ceiling first exceeds 2 at M=8.')
print('M acceptance eta lambda2 triplet_ceiling')
for m in (1, 2, 3, 4, 7, 8, 10, 15, 20, 25, 32, 64):
    print(m, format(multiplicity(m, 0)/4**m, '.8f'), eigen(m, 1), eigen(m, 2),
          format(triplet(m)[1], '.8f'))
