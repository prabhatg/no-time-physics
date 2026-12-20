# Agent B independent checks for LAW-0351 (#744)
import sympy as sp, mpmath as mp
from math import factorial
print("1. Recoil and 3/8 identity")
m,M,g=sp.symbols('m M g',positive=True)
mu=m*M/(m+M); Mg=m+M-mu*g**2/2; D=sp.Rational(3,8)*mu*g**2; Mx=Mg+D
P=(Mx**2-Mg**2)/(2*Mg); Q=(Mx**2-Mg**2)/(2*Mx)
print(" 2PQ/(P+Q)-Delta =",sp.simplify(2*P*Q/(P+Q)-D))
print(" Delta/(P/Q-1)-Mg =",sp.simplify(D/(P/Q-1)-Mg))
a=1/(m*g); b=1/(M*g)
print(" Delta(Mg+4D/3)ab =",sp.simplify(D*(Mg+4*D/3)*a*b))
print(" Delta(a+b)/g =",sp.simplify(D*(a+b)/g))
print(" note: Mg+4Delta/3 = m+M exactly:",sp.simplify(Mg+4*D/3-(m+M)))
Z,y,A=sp.symbols('Z y A',positive=True); a2=A+Z*y
print(" form-factor inversion B-A^2 check:",sp.expand((a2**2-Z*y**2)-A**2-(2*Z*A*y+Z*(Z-1)*y**2)))
print("2. Fourth-channel Wick coefficient and b5")
c=[1,-6,6,-1]
print(" sum c_j c_k (j+4-k)!(4-j+k)! =",sum(c[j]*c[k]*factorial(j+4-k)*factorial(4-j+k) for j in range(4) for k in range(4)))
H2,v=sp.symbols('H2 v')
b=lambda n:(n-1)*(2*n-1)*(sp.Rational(n,6)*H2+v)
print(" b2,b3,b4,b5 =",[sp.expand(b(n)) for n in (2,3,4,5)])
print(" 5b5-54b3+120b2 =",sp.expand(5*b(5)-54*b(3)+120*b(2)))
h,v3,k4=sp.symbols('h v3 k4'); b3=5*h+10*v3; c3=4*h**2+15*h*v3+15*v3**2+5*k4
print(" 4c3-(3/5)b3^2 =",sp.expand(4*c3-sp.Rational(3,5)*b3**2))
print(" rival (1,1,.15) vs (2,.5,0):",[(5*hh+10*vv, 4*hh**2+15*hh*vv+15*vv**2+5*kk) for hh,vv,kk in ((1,1,.15),(2,.5,0))])
print("3. Scalar wave: trace on shell and the long-wavelength limit")
w,k,cs,psi=sp.symbols('omega k c_s psi')
T=lambda kk:(kk**2-3*w**2+2*cs*kk**2)*psi   # Fourier trace, (-+++)
print(" T(k=omega) =",sp.factor(T(w)),"; T(k=0) =",T(0))
print(" ratio stress/density amplitude = c_s; for an elastic body c_s ~ (v_sound/c)^2")
for name,vs in (("steel bar",5.9e3),("Earth mantle",1.2e4),("white dwarf",3e6),("neutron star",1e8)):
    print("  %-12s c_s ~ %.1e"%(name,(vs/2.998e8)**2))
mp.mp.dps=20
F=lambda x:mp.hyp0f1(5.5,-x**2/4)
print(" F(.1)=",F(0.1)," F(3)=",F(3))
print("4. Flat ordering fraction from the Beta-product law")
for d in (2,3,4,3.76):
    lhs=mp.gamma(1+d/2)*mp.gamma(d)/mp.gamma(1.5*d)
    rhs=mp.gamma(d+1)*mp.gamma(d/2)/(2*mp.gamma(1.5*d))
    print("  d=",d,lhs,rhs)
print("5. Induced-gravity weights (heat kernel a1, per real minimal scalar = 1)")
xi=sp.symbols('xi')
w_s=lambda x:1-6*x; w_weyl=1; w_dirac=2; w_vec=-4
print(" A's content: complex conformal scalar + photon:",2*w_s(sp.Rational(1,6))+w_vec)
SM=45*w_weyl+12*w_vec+4*w_s(xi)
print(" Standard Model (45 Weyl, 12 gauge vectors, Higgs doublet xi):",sp.expand(SM))
print(" with three right-handed neutrinos:",sp.expand(SM+3))
print(" positive G needs xi <",sp.solve(SM,xi)[0],"or, with nu_R,",sp.solve(SM+3,xi)[0])
print(" A's benchmark 4*pi/3 =",float(4*sp.pi/3),"; xi giving it with nu_R:",float(sp.solve(SM+3-4*sp.pi/3,xi)[0]))
