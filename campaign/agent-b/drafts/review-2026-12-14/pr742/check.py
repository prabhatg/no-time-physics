import sympy as sp, mpmath as mp
H2,v=sp.symbols('H2 v')
b2=H2+3*v; b3=5*H2+10*v; b4=14*H2+21*v
print("== 1. The three-channel relations")
print(" 21 b3 - 35 b2 - 5 b4 =",sp.simplify(21*b3-35*b2-5*b4)," ; (3 b3 - 10 b2)/5 - H^2 =",sp.simplify((3*b3-10*b2)/5-H2))
m=sp.symbols('m')
P=m*(m+1)*(2*m+1)/6; Q=m*(2*m+1)
print(" pattern: b_(m+1) = [m(m+1)(2m+1)/6] H^2 + [m(2m+1)] v reproduces m=1,2,3:",[(P.subs(m,k),Q.subs(m,k)) for k in (1,2,3)])
print(" if it continues, the next channel is b5 =",P.subs(m,4),"H^2 +",Q.subs(m,4),"v")
print("== 2. Ordering fraction in flat d dimensions (Myrheim-Meyer): comparable fraction = Gamma(d+1)Gamma(d/2)/(2 Gamma(3d/2))")
cf=lambda d: mp.gamma(d+1)*mp.gamma(d/mp.mpf(2))/(2*mp.gamma(3*d/mp.mpf(2)))
for d in [2,3,4]: print("  d=%d: %s"%(d,mp.nstr(cf(d),6)))
for P_ in [0.101889,0.122199]:
    d=mp.findroot(lambda d: cf(d)-P_,3.8)
    print(" comparable fraction %.6f read as a FLAT interval gives dimension d = %s"%(P_,mp.nstr(d,5)))
print(" so curvature and dimension are degenerate in this one number; fixing d = 4 is an assumption")
