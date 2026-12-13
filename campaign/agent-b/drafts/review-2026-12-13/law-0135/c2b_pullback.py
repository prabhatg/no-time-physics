import sympy as sp
kap,S,P,X,eps,t=sp.symbols('kappa S P X epsilon t')
a,b,c,d=sp.symbols('a b c d')
Dt=1-2*kap*S-kap**2*P**2
SGt=(S+2*kap*P**2-kap**2*S*P**2)/Dt**2; PGt=P/Dt
ell=lambda s,p: a*s**2+b*p**2+c*s**3+d*s*p**2
ser=sp.expand(sp.series((Dt*ell(SGt,PGt)).subs({S:t**2*S,P:t**2*P}),t,0,13).removeO())
for deg in (4,6,8):
    poly=sp.Poly(ser.coeff(t,deg),S,P)
    print(deg,{m:sp.factor(cf) for m,cf in zip(poly.monoms(),poly.coeffs())})
LG=ser.subs(t,1)
T=1/kap; U0=-T*sp.sqrt(1-2*kap*S-kap**2*P**2)
def gap(L):
    U=U0+eps*L; US=sp.diff(U,S); USS=sp.diff(U,S,2); UPP=sp.diff(U,P,2)
    sub={S:-X/2,P:0}
    ny=(US/(US-X*USS)).subs(sub); nz=(1+X*UPP/US).subs(sub)
    return sp.series(sp.diff(nz-ny,eps).subs(eps,0),X,0,3).removeO()
gG=gap(sp.Poly(ser.coeff(t,4)+ser.coeff(t,6)+ser.coeff(t,8)+ser.coeff(t,10)+ser.coeff(t,12),S,P).as_expr())
print('G gap X coeff',sp.factor(gG.coeff(X,1)),' X^2 coeff',sp.factor(gG.coeff(X,2)))
A,C=sp.symbols('A C')
print('equal A,C: G X^2 ->',sp.factor(gG.coeff(X,2).subs({a:A,b:A,c:C,d:C})))
