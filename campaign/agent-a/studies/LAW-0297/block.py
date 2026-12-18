"""Arb certificates for the compact-block control. No numerical lattice truncation."""
from flint import arb as A, ctx
from itertools import combinations

ctx.prec = 192
pi = A.pi()
def out(*args):
    print(*(v.str(13) if isinstance(v,A) else v for v in args))

# Three tangent aliases of k=e2/3. Entries are squared |k+G| with the
# actual tangent index adjusted to e1 for the coordinate normal.
for name,dt,aliases in [
    ('coordinate', A(1), [(1,A(1)/9), (1,(2*pi-A(1)/3)**2),
                           (-1,(pi+A(1)/3)**2+2*pi*pi)]),
    ('root', 1/A(2).sqrt(), [(1,A(1)/9), (1,(2*pi-A(1)/3)**2),
                              (-1,2*pi*pi+A(1)/9)])]:
    z = [s*(-dt*k2.sqrt()).exp() for s,k2 in aliases]
    bound = (2*dt)**3
    for a in z:
        bound *= a*a
    for a,b in combinations(z,2):
        bound *= (a-b)**2
    h = [[2*dt*sum(a**(i+j) for a in z) for j in (1,2,3)] for i in (1,2,3)]
    (a,b,c),(_,d,e),(_,_,f) = h
    det = a*(d*f-e*e)-b*(b*f-c*e)+c*(b*e-c*d)
    assert (det-bound).contains(0) and bound>0
    out(name,'alias decays',*z)
    out(name,'trace Gram determinant contribution',bound)
    # O=bar chi(x) chi(2x), x on the first positive slice
    R = 2*dt
    norm = 4/(pi**4*R**3*(2*R)**3)
    assert norm>0 and -norm<0
    out(name,'neutral reflected norms, baseline and sign flip',norm,-norm)
    # Equal-weight vector average of masses +/-1/2, coefficient c=1
    def response(r):
        u = r/2
        return (1+u*u*u.bessel_k(2)/2)**2
    p,q = response(R),response(2*R)
    assert p>q and q>1
    out(name,'neutral scalar relative factors and double ratio',p,q,q/p)

# e B=1/8, k_parallel=1/4, smearing radius 1/2, center on orbital axis.
b = A(1)/8
k = A(1)/4
R = A(1)/2
floor = (-b*R**2/4-k*R).exp()*(k*R).cos()
assert floor>0 and R*R<A(1)/2
out('lowest magnetic branch, energy, normalized overlap floor',k,floor)

# Naive straight-link gauging in flux pi, spectator anchored on vertex 0.
# With d=64/81 the vector (-1,1,1) has eigenvalue -47/81.
from fractions import Fraction as Q
d = Q(16,18)**2
v = (-1,1,1)
g = ((1,d,d),(d,1,-d),(d,-d,1))
lam = 1-2*d
assert [sum(a*b for a,b in zip(row,v)) for row in g]==[lam*b for b in v]
assert lam==Q(-47,81)
print('flux pi, t=2, normalized neutral eigenvalue',lam)
out('unit coefficient-vector reflected norm',4*A(-47)/(81*pi**4*4**6))
