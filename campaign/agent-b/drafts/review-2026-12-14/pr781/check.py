import sympy as sp, mpmath as mp
x,z,L,p=sp.symbols('x z L p',positive=True)
P=(1-x)**4*(1+4*x+x**2)
print("1. P(x) expanded:",sp.expand(P),"(A: exponents 0,2,3,4,6 with 1,-9,16,-9,1)")
M=sp.integrate(sp.expand(P)*x**(z-1),(x,0,1))
print("   Mellin transform on (0,1):",sp.factor(sp.simplify(M)),"(A: 144/[z(z+2)(z+3)(z+4)(z+6)])")
print("2. Recovery formula on power-law weights B(t)=t^-p (p>8):")
a=8-p; Mz=sp.factor(sp.simplify(M.subs(z,p-8)))
f=sp.pi**2/36*L**a*Mz
E=lambda g: -L*sp.diff(g,L)
lhs=f
for i in (6,4,3,2,0): lhs=E(lhs)+i*lhs
print("   E(E+2)(E+3)(E+4)(E+6) f / (4 pi^2 L^8 B) =",sp.simplify(lhs/(4*sp.pi**2*L**8*L**(-p))))
print("3. Sign threshold (288/pi)^(1/4) =",mp.nstr(mp.mpf(288/mp.pi)**0.25,14),"(A 3.0942874348765)")
