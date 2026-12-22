"""LAW-0411 independent finite witnesses. SymPy, integer/radical arithmetic."""
import sympy as sp
print("SymPy", sp.__version__)
x, t, a, b, e = sp.symbols("x t a b e", real=True)
D = sp.diag(3, 2, 1)
def mat(d, r, l=None):
    return sp.BlockMatrix([[sp.zeros(3) if l is None else l, d],
                           [d.T, r]]).as_explicit()
def cp(m):
    return sp.factor(m.charpoly(x).as_expr().subs(m.charpoly(x).gen, x))
# Real symmetric witnesses. A repeated positive Takagi mass would repeat
# an eigenvalue of M^2, with or without a sign change in M.
q = sp.prod(x*x-i*i for i in range(1,4))
m = mat(D, t*sp.ones(3))
assert sp.expand(cp(m)-q+t*sp.diff(q,x)/2) == 0
assert sp.gcd(q, sp.diff(q,x)) == 1
print("rank-one p(x)", cp(m))
for T in (1, 10**9):
    poly = (m.subs(t,T)**2).charpoly()
    assert poly.discriminant() != 0
    print("t",T,"M^2 squarefree",poly.discriminant() != 0)
# Active count witness. m1 is below 1/10 since x^2+100x-9>0 there.
n = mat(sp.diag(3,2,sp.Rational(1,100)),sp.diag(100,0,0))
assert sp.expand(cp(n)-(x*x-100*x-9)*(x*x-4)*(x*x-sp.Rational(1,10000))) == 0
print("three light, only two active combinations",cp(n))
# Full-rank rival, fixing D and the largest right singular scale
# by a common M. Direct all-three-light test at x=1/10.
f = mat(D,100*sp.eye(3))
assert sp.expand(cp(f)-sp.prod(x*x-100*x-i*i for i in (1,2,3))) == 0
print("full-rank aligned control",cp(f))
Q = sp.Matrix([[a,e],[0,b]])
assert sp.expand(cp(Q.T*Q)-(x-a*a)*(x-b*b)+x*e**2)==0
print("squared triangular singular polynomial",cp(Q.T*Q))
# Sharp sigma4 at e=0, at positive e and with degenerate R.
for B, expected in [
    (mat(D,sp.diag(20,0,0)),(x*x-20*x-9)*(x*x-4)*(x*x-1)),
    (mat(D,sp.Matrix([[20,0,0],[0,0,sp.sqrt(45)/2],[0,sp.sqrt(45)/2,0]])),
     (x*x-20*x-9)*(x*x-16)*(x*x-sp.Rational(1,4))),
    (mat(sp.diag(2,2,1),sp.eye(3)*10),
     (x*x-10*x-4)**2*(x*x-10*x-1))]:
    assert sp.expand(cp(B)-expected)==0
    print("sharp example",cp(B))
d = sp.Rational(3147,10000)
M = 514000000
bound = 2*d*d/(sp.sqrt(M*M+4*d*d)+M)
print("illustrative lower bound eV",sp.N(bound*10**9,12))
print("passed")
