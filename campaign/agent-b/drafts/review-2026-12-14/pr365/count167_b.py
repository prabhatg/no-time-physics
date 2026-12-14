"""Agent B independent checks of LAW-0167 (PR #365). Own numpy code; no reuse of A's scripts."""
import numpy as np, math
from math import pi
def simpson(f,a,b,n=20000):
    x=np.linspace(a,b,n+1); y=f(x); h=(b-a)/n
    return h/3*(y[0]+y[-1]+4*y[1:-1:2].sum()+2*y[2:-1:2].sum())
print("== 1. H^4 V for power laws a ~ t^p (closed form vs direct cone integral) ==")
for p,name in ((0.5,'radiation'),(2/3,'dust')):
    cf=4*pi*p**4/(3*(1-p)**3)*simpson(lambda u:u**(3*p)*(1-u**(1-p))**3,0,1)
    # direct: t=1, H=p; V=(4pi/3) int_0^1 a^3(t') (int_t'^1 dt''/a)^3 dt', a=t^p
    chi=lambda tp:(1-tp**(1-p))/(1-p)
    V=4*pi/3*simpson(lambda tp:tp**(3*p)*chi(tp)**3,0,1)
    print(f"{name}: closed {cf:.6f} direct {p**4*V:.6f}; unit rms fraction 1/(3sqrt) = {1/(3*math.sqrt(cf)):.4f}")
print("== 2. Today's cone in the reference LCDM (Om .3, Or 9e-5, OL .69991), H*=H0 ==")
Om,Or=0.3,9e-5; OL=1-Om-Or
E=lambda a:np.sqrt(Om*a**-3+Or*a**-4+OL)
# conformal time eta(a)=int da/(a^2 E); V(eta0)=(4pi/3) int a(eta)^4 (eta0-eta)^3 d eta = (4pi/3) int a^4 (eta0-eta(a))^3 da/(a^2E)
la=np.linspace(math.log(1e-12),0,400001); a=np.exp(la)
deta=1/(a*E(a))   # d eta / d ln a
eta=np.concatenate([[0],np.cumsum((deta[1:]+deta[:-1])/2*np.diff(la))])+1e-12/math.sqrt(Or)  # radiation start
eta0=eta[-1]
integrand=a**4*(eta0-eta)**3*deta
x0=4*pi/3*np.trapezoid(integrand,la)
print("H0^4 V(today) =",x0,"(A: 0.12911)")
sig=1/(3*math.sqrt(x0)); rho=sig*2.5e-11/0.69991
print("unit rms D =",sig,"; rms density eV^4 =",rho,"(A: 3.31e-11; observed 2.5e-11)")
print("== 3. Lens identity L=V(u)+(d^2-h^2)/(4d) V'(u) vs direct section integral (dust a=eta^2) ==")
Vf=lambda e: 4*pi/3*simpson(lambda y:y**8*(e-y)**3,0,e,4000)
Vp=lambda e: 4*pi*simpson(lambda y:y**8*(e-y)**2,0,e,4000)
def lens(r1,r2,d):
    if r1+r2<=d: return 0.
    if abs(r1-r2)>=d: return 4*pi/3*min(r1,r2)**3
    return pi/(12*d)*(r1+r2-d)**2*(d*d+2*d*(r1+r2)-3*(r1-r2)**2)
for e1,e2,d in ((1.0,1.0,0.6),(1.0,0.8,0.5),(1.2,0.9,1.0)):
    u=(e1+e2-d)/2; h=abs(e1-e2)
    direct=simpson(np.vectorize(lambda y:y**8*lens(e1-y,e2-y,d)),0,min(e1,e2),20000)
    print(f"eta=({e1},{e2}) d={d}: direct {direct:.8f} identity {Vf(u)+(d*d-h*h)/(4*d)*Vp(u):.8f}")
print("== 4. Equal-time correlation (1-s)^(n+3)[1+(n+2)s/2] ==")
for n,s in ((4,0.5),(8,0.25)):
    e=1.0; d=2*s*e; u=e-d/2
    V=lambda t:4*pi/3*simpson(lambda y:y**n*(t-y)**3,0,t,4000); Vd=lambda t:4*pi*simpson(lambda y:y**n*(t-y)**2,0,t,4000)
    print(f"n={n} s={s}: overlap/V {(V(u)+d/4*Vd(u))/V(e):.8f} formula {(1-s)**(n+3)*(1+(n+2)*s/2):.8f}")
print("== 5. Small-separation increment variances (dust, eta=1): radial vs transverse ==")
e=1.0; Ve=Vf(e); A=Vp(e)/Ve
for h in (1e-2,3e-3):
    R=2*(1-math.sqrt(Vf(e-h)/Ve))          # nested cones on one ray
    b=h; u=e-b/2; T=2*(1-(Vf(u)+b/4*Vp(u))/Ve)   # equal time, separation b
    print(f"h=b={h}: R/(A h)={R/(A*h):.4f}  T/(A b/2)={T/(A*b/2):.4f}  T/R={T/R:.4f} -> 1/2 so 2S_theta/S_z = b/h = H D_M dtheta/(c dz)")
print("== 6. What the CMB proxy leaves of the distance signal ==")
for q in (1.22e-7,1.22e-11):
    print(f"q={q:g}: transverse slope ratio at z=.510 becomes {0.311*q:.3g} per radian (local value .311)")
