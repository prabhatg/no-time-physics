import sympy as sp
from mpmath import mp, mpf, findroot, sqrt
mp.dps=30
# 1. large-T health implication
A,B,t,d,th,J=sp.symbols('A B t d theta J')
Xs=A+B*d; Y=A+B*t
print("Y-theta*Xs - [(1-theta)Xs+B(a-b)] =",sp.simplify(Y-th*Xs-((1-th)*Xs+B*(t-d))))
print("A=1,B=-1, theta=1: 1+2At+Bt^2 - B(d-t)^2 + (J(d)...) check:")
Jd=1+2*A*d+B*d**2
# with 2W=theta J and W=J+(a-b)Xs at theta=1: J + 2(t-d)Xs = 0
expr=sp.expand((Jd+2*(t-d)*Xs).subs({A:1,B:-1}))
print("  J+2(a-b)Xs =",sp.factor(expr),"  vs 1+2t-t^2-(-(d-t)^2)... :",sp.expand(expr-(1+2*t-t**2+(d-t)**2)))
print("  so 1+2t-t^2 = -(d-t)^2 < 0 => t<1-sqrt2 => a < 2-sqrt2 =",sp.N(2-sp.sqrt(2),10))
# 2. Yukawa strength: (4/3)*(1/(2p)+r/(2p)) = (4/3)(1-p)/p
p=mpf('0.0086543123993'); r=1-2*p; c=p/r
print("massive-mode strength (4/3)(1-p)/p = %.6f ; plus massless 1 = %.6f"%((mpf(4)/3)*(1-p)/p,1+(mpf(4)/3)*(1-p)/p))
# 3. exact endpoint numbers, A=1,B=-1, b=.99
Av,Bv=1,-1; At,Bt=1-Av,1-2*Av+Bv
b=mpf('0.99'); dd=b-1; z=1/b-1
U=lambda dd,A_,B_: 3*dd+3*A_*dd**2+B_*dd**3
Jf=lambda dd,A_,B_: 1+2*A_*dd+B_*dd**2
V=lambda tt,dd,A_,B_: U(dd,A_,B_)+(tt-dd)*Jf(dd,A_,B_)
X=2*c*U(z,At,Bt); rho0=b**2*X-U(dd,Av,Bv)
def resid(a):
    n=1/a; y=1/b
    D=(X-3*c*2*V(n-1,y-1,At,Bt))/2
    Xi=rho0+U(dd,Av,Bv); Di=(Xi+3*(rho0/3)-3*V(a-1,dd,Av,Bv))/2
    return Di-a*b*D
a0=findroot(resid,1.03)
print("X=%.11f rho0=%.10f a0=%.9f   (A: .00053370582, .0302220851, 1.03041098)"%(X,rho0,a0))
# 4. cosmological bound H_leaf/m < .312 for A=1,B=-1
fmax=sqrt(2); ymin=1-1/sqrt(2)
Hhub=sqrt(2*c*fmax/3)
print("H_hub/m <= %.5f ; H_leaf/m < %.5f (A: .312); x/3 bound 2c sqrt2/3 = %.6f (A: <.00831)"%(Hhub,Hhub/ymin,2*c*sqrt(2)/3))
print("Yukawa strengths 2/(3p), 2r/(3p) = %.5f, %.5f (A: 77.03289, 75.69955)"%(2/(3*p),2*r/(3*p)))
