import sympy as sp, math
a,W,b,t=sp.symbols('a Omega b tau',positive=True)
V=W**2*a**2/2-b*a**4
sad=sp.solve(sp.diff(V,a),a); print("saddle a^2 =",sp.simplify(sad[0]**2)," barrier =",sp.simplify(V.subs(a,sad[0])))
A=W*sp.sech(W*t)/sp.sqrt(2*b)
eom=sp.simplify(sp.diff(A,t,2)-sp.diff(V,a).subs(a,A)); print("bounce solves a''=V'(a):",sp.simplify(eom.rewrite(sp.exp)))
B=sp.integrate(sp.diff(A,t)**2,(t,-sp.oo,sp.oo)); print("bounce action =",sp.simplify(B))
print("0.017 s in years: log10 =",math.log10(0.017/3.156e7))
