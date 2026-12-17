import sympy as S
y,n,X,k=S.symbols('y n X k')
F=X/y**2;L=n/y
R=3*(X/y**2+1-1/y)
v=n*(-2*R/3+(1/n-1/y)/2)
Z=-3*F+R/3-2/y+3
dZ=-6*v/y-4*L*R/3+2*(n-y)/y**2
T=3*((3*n*F+v)*Z+X*dZ/y)+2*k/y**2*(v+n*F)
D=-1/n*(3*v*v+18*n*F*v+S.Rational(27,2)*n*n*F*F)+n/y**2*k*F+n*R/3*(-S.Rational(3,2)*F-2*k/y**2)-(S.Rational(9,2)+6*n/y-S.Rational(27,2)*n)*F-T/2
A=n*(-3*F+2*R)
B=6*v/y+9*n*F/y+2*n*k/y**3+n*R/y-n*(6/y-9)/y
for q in [A,B,D]:print(S.factor(q))
print(S.factor((D.subs(k,0))))
