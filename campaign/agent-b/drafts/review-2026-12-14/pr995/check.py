import sympy as sp
T,W0,c,b=sp.symbols('T Omega0 c b',positive=True)
f=(W0**2+c*T**2)**2/(16*b*T)
sol=sp.solve(sp.diff(f,T),T); Ts=[s for s in sol if s.is_positive][0]
print("T* =",Ts," Omega*/Omega0 =",sp.simplify(sp.sqrt(W0**2+c*Ts**2)/W0), "=",float(2/sp.sqrt(3)))
print("nonlinear 1.15585 vs 1.15470: diff %.3f%%"%((1.15585/1.154700538-1)*100))
