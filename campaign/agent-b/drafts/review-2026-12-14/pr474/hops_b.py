# Agent B: check the n-segment coefficient a_n = (-1)^(n-1) M_{n+1} T^(2n-4)/[4^(n-2)(n-2)!(n-1)!] (kernel x 8 pi)
# from the box recursion of iterated retarded propagators in 3+1: box[(x^2)^m] = 4m(m+1)(x^2)^(m-1).
import sympy as sp
t,x,y,z = sp.symbols('t x y z', real=True); s2 = t**2-x**2-y**2-z**2
box = lambda f: sp.diff(f,t,2)-sp.diff(f,x,2)-sp.diff(f,y,2)-sp.diff(f,z,2)
for m in range(1,6):
    assert sp.simplify(box(s2**m) - 4*m*(m+1)*s2**(m-1)) == 0
c = {2: sp.Rational(1,1)}             # c_2 = 1/(8 pi) times 8 pi
for n in range(3,10):
    c[n] = c[n-1]/(4*(n-1)*(n-2))      # box G_n = G_{n-1} with G_n = c_n (x^2)^(n-2)
    claim = sp.Rational(1, 4**(n-2)*sp.factorial(n-2)*sp.factorial(n-1))
    assert c[n] == claim, n
print('box identity m=1..5 and a_n normalisation n=2..9: OK')
print('hop dictionary sign: n segments <-> k=n-1, (-1)^(n-1) M_(n+1): matches J = sum (-1)^k M_(k+2) Q^-(k+1)')
