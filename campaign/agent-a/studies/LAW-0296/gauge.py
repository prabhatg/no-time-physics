"""D4 triangle Hessian and acoustic poles. Exact SymPy arithmetic."""
from itertools import combinations, permutations
import sympy as s

I = range(4)
ij = list(permutations(I, 2))
tau = s.symbols('t')
c, h, f = [s.symbols(r + '0:4') for r in ('c', 'h', 'f')]

# Choose orientations +i +/-j for i<j. Midpoint phase of two edges
# sharing an end projects to +/- twice a cosine. Its argument is a root/2.
roots = [tuple(int(l == i) + sign*int(l == j) for l in I)
         for i, j in combinations(I, 2) for sign in (1, -1)]
def incidence(r, v):
    z = sum(a*b for a, b in zip(r, v))
    if abs(z) != 1:
        return 8 if r == v else 0
    delta = [a-z*b for a, b in zip(r, v)]
    i, j = [l for l in I if delta[l]]
    return -2*z*(c[i]*c[j] - delta[i]*delta[j]*h[i]*h[j])

Lk = s.Matrix([[incidence(r, v) for r in roots] for v in roots])
R = s.Matrix([[r[i]*abs(r[j]) for i, j in ij] for r in roots])
K = s.Matrix([[2*int((i,j) == (k,l)) -
               (c[j]*c[l] if i == k and j != l else 0) -
               (h[i]*h[k] if j == l and i != k else 0)
               for k, l in ij] for i, j in ij])
assert R.T*R == 2*s.eye(12)
assert (R.T*Lk*R - 8*K).expand().is_zero_matrix
assert (K*s.Matrix([h[i]*c[j] for i, j in ij])).expand().subs({c[i]**2:1-h[i]**2 for i in I}).expand().is_zero_matrix
K0 = K.subs(dict.fromkeys(c, 1)).subs(dict.fromkeys(h, 0))
assert K0.eigenvals() == {0:4, 3:8}
print('Hessian 8K, null gauge vector, K(0) multiplicities 4 and 8')

# Check direct, optical and mixed terms of the Schur expansion.
def dot(a, b):
    return sum(u*v for u, v in zip(a,b))
def H(n):
    return sum(a**n for a in h)
D = H(2)
N = dot(f, f)
L = dot(h, f)
A = sum(h[i]**2*f[i]**2 for i in I)
M = sum(h[i]**3*f[i] for i in I)
U = [D*f[i]-h[i]*L for i in I]
W = {(i,j): h[j]*f[i]-h[i]*f[j] for i,j in ij}
C = s.diag(*(c[j] for i,j in ij))
# The product has only c^2 powers.
T = (C*K*C).applyfunc(lambda e: e.subs({c[i]**2:1-h[i]**2 for i in I}))
T = T.applyfunc(lambda e: e.subs({h[i]:tau*h[i] for i in I}, simultaneous=True).expand())
T2 = T.applyfunc(lambda e:e.coeff(tau, 2))
T4 = T.applyfunc(lambda e:e.coeff(tau, 4))
v = s.Matrix([f[i] for i,j in ij])
vec = s.Matrix([U[i]-h[j]*W[i,j] for i,j in ij])
assert (T2*v-vec).expand().is_zero_matrix
assert (T4*v+s.Matrix([h[j]**2*vec[n] for n,(i,j) in enumerate(ij)])).expand().is_zero_matrix
assert (dot(v,(T2+T4)*v)-((2-D)*(D*N-L**2)+D*A+H(4)*N-2*L*M)).expand() == 0
t = s.Matrix([U[i]/3-h[j]*W[i,j] for i,j in ij])
assert (K0*vec-3*t).expand().is_zero_matrix
assert (dot(t,t)-H(4)*N-D*A+2*L*M+(D**2*N-D*L**2)/3).expand() == 0

def null(expr):
    # Test homogeneous terms on D=L=0. h0 is nonzero on the physical
    # light cone except at the origin. f0 is eliminated by L=0.
    expr = (expr.subs(f[0],-dot(h[1:],f[1:])/h[0])*h[0]**2).expand()
    return s.rem(expr, D, h[0]) == 0

assert null(dot(t,T4*v)+H(6)*N)
assert null(dot(t,T2*t)+4*H(6)*N-2*H(4)*A+2*M**2)
x, y, z, w, k = s.symbols('x y z w k')
q = s.sin(k/2)**2
assert s.series(4*(q+q**2/3+q**3/9)-k**2+k**6/240,k,0,8).removeO() == 0
print('all-direction Schur identities, transverse quadratic form (p^2 - sum(p_i^6)/240)/2')

# Build symmetry-reduced blocks from K, with x=h0^2, y=h1^2.
def polarizations(n):
    cb = {c[j]: c[1] if j <= n else 1 for j in (2,3)}
    hb = {h[j]: h[1] if j <= n else 0 for j in (2,3)}
    B = K.subs(cb).subs(hb)
    if n < 3:
        indices = [l for l, (i,j) in enumerate(ij) if i == 3]
        V = s.eye(12)[:,indices]
    else:
        indices = []
    swap = [0,2,1,3]
    rows = [(1,0),(1,2),(1,3),(0,1),(3,1)]
    for label in (['row'] if n == 1 else ['row','odd'] if n == 2 else ['odd']):
        if label == 'odd':
            V = s.zeros(12, n+2)
            for col,(i,j) in enumerate(rows[:n+2]):
                V[ij.index((i,j)),col] = 1
                V[ij.index((swap[i],swap[j])),col] = -1
        Q = (V.T*V).inv()*V.T*B*V
        assert (B*V-V*Q).expand().is_zero_matrix
        det = s.factor(Q.det().expand().subs({h[0]**2:x, h[1]**2:y, c[0]**2:1-x, c[1]**2:1-y}))
        assert det.free_symbols <= {x,y}
        yield label,det

for n in (1,2,3):
    for label,det in polarizations(n):
        # E^2 = n k^2 + z k^4 + w k^6
        u = -n*k**2-z*k**4-w*k**6
        def S(a):return a/4-a**2/48+a**3/1440
        coeff = s.series(det.subs({x:S(u),y:S(k**2)}),k,0,7).removeO()
        assert coeff.coeff(k, 2) == 0
        sol = s.solve([coeff.coeff(k,j) for j in (4,6)], [z,w], dict=True)
        assert sol == [{z:0, w:s.Rational(n**3-n,240)}]
        print(n,label,det,'quartic',sol[0][z],'sextic',sol[0][w])
        if n == 2 and label == 'odd':
            assert s.factor(det.subs(y,s.Rational(1,2))+(x*x-16*x-35)/2) == 0
            print('face odd, y=1/2, x roots 8 +/- sqrt(99)')
