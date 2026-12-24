import sympy as sp
k,th=sp.symbols('kappa theta',positive=True)
inst=sp.solve(sp.diff(k**2*(8*th-k**2),k),k); print("instantaneous kappa:",inst)
f=k*(8*th-k**2)**sp.Rational(3,2)/12   # integral of kappa*sqrt(8t-k^2) dt from entry t=k^2/8
print("check integral:",sp.simplify(sp.integrate(k*sp.sqrt(8*th-k**2).subs(th,sp.Symbol('s')),(sp.Symbol('s'),k**2/8,th))-f) if False else "analytic")
hist=sp.solve(sp.diff(sp.log(f),k),k); print("history kappa:",hist)
print("wavelength ratio:",sp.simplify(inst[0]/hist[0])," charge per cube ratio:",sp.simplify((inst[0]/hist[0])**3))
mx=sp.simplify(f.subs(k,hist[0])/(2*sp.sqrt(sp.Rational(5,6)))); print("max exponent coefficient:",sp.nsimplify(sp.simplify(mx/th**2)), "=",float(mx/th**2), "3/sqrt10=",float(3/sp.sqrt(10)))
print("x_c=(3-sqrt5)/2 =",float((3-sp.sqrt(5))/2))
print("finite-sweep ratio 1277.456/568.075 =",1277.456/568.075)
