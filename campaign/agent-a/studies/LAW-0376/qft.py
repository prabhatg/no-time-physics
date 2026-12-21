"""Contact and conserved-mode audit. Run beside qftplan.md with pinned packages."""
from hashlib import sha256
from pathlib import Path
from flint import arb as R, ctx
from sympy import Matrix, Rational as Q, eye, simplify, symbols, zeros

ctx.prec = 192
print("plan", sha256(Path(__file__).with_name("qftplan.md").read_bytes()).hexdigest())
K = Matrix([[2,-1],[-1,2]])
u = Matrix([1,-1])
U = u*u.T
P = {1:eye(2)-U/2, 3:U/2}
I = eye(2)
assert P[1]+P[3] == I
z = symbols("z", real=True)
for lam, p in P.items():
    assert p*p == p and K*p == lam*p
    # positive-frequency symmetrized line area divided by pi
    nu = R(lam).sqrt()
    sym = 1/(2*nu*(nu/2).tanh())
    loss = sym*(nu/2).tanh()
    assert (loss*2*nu).contains(1)
    print("squared frequency",lam,"sym/pi, loss/pi projected",sym.str(12),loss.str(12))
assert U.rank() == 1 and K*u == 3*u
print("zero sym/2pi",list(U),"zero commutator",list(zeros(2)))
A = sum((p/(lam-z**2) for lam,p in P.items()),zeros(2))
assert simplify((K-z**2*I)*A-I) == zeros(2)
assert sum((p/lam for lam,p in P.items()),zeros(2)) == K.inv()
print("first loss moment 2/pi",list(sum(P.values(),zeros(2))))
print("spectral static response",list(K.inv()))
def diagonal(d,x):
    return Matrix([[d,x],[x,d]])
def pd(A):
    return A == A.T and A[0,0] > 0 and A.det() > 0

xs = []
for s in [1,-1]:
    C = diagonal(3,s*Q(1,3))
    B = A-C
    frozen = B.subs(z,0)
    iso = frozen+U
    assert pd(C) and pd(-frozen) and pd(-iso)
    assert frozen[0,1] == (1-s)*Q(1,3) and iso[0,1] == frozen[0,1]-1
    assert B.subs(z,Q(1,2))[0,1] == {1:Q(5,33),-1:Q(9,11)}[s]
    # Rectangular quasi-static work into port i = - integral F_i df_i
    rectangle = [Matrix(v) for v in [(0,0),(1,0),(1,1),(0,1),(0,0)]]
    work = zeros(2,1)
    for a,b in zip(rectangle,rectangle[1:]):
        work -= (frozen*((a+b)/2)).multiply_elementwise(b-a)
    assert work[0] == frozen[0,1] and sum(work) == 0
    print("sign",s,"frozen, iso, driven at 1/2",frozen[0,1],iso[0,1],B.subs(z,Q(1,2))[0,1],
          "rectangle work",list(work), "min Hessian eigenvalue",min((-iso).eigenvals()))
    xs.append(B)
assert xs[0]-xs[1] == diagonal(0,-Q(2,3))
# Real part of a unit static Debye susceptibility.
for ratio in [Q(1,1000), Q(1), Q(1000)]:
    r = 1/(1+ratio**2)
    assert r > 0 and r < 1
    print("omega/gamma",ratio,"relaxing cross real correction",-r)
# Additional inertial-contact challenge with identical static calibration.
eta = Matrix.diag(-1,1,1,1)
k = Matrix(symbols("w k1 k2 k3",real=True))
tensor = (k.T*eta*k)[0]*eta-k*k.T
assert simplify(tensor*eta*k) == zeros(4,1)
xx = []
for s in [1,-1]:
    Z = diagonal(2,s)
    assert pd(Z)
    B = xs[0]+z**2*Z
    xx.append(B)
    print("kinetic sign",s,"DC, 1/2",B.subs(z,0)[0,1],B.subs(z,Q(1,2))[0,1])
assert (xx[0]-xx[1]) == diagonal(0,2*z**2)
print("Ward tensor exactly transverse. DC indistinguishable. Difference at 1/2",Q(1,2))
