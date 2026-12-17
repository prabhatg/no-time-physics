# Agent B checks for LAW-0245: barrier (backward equations), stiff-phase bound, and a rest start in the heavy regime.
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
# 1. Rederive A's backward equations from the forward system (x=mt, l=ln(a_R/a), dl/dx=-h)
h,Y,V,r,F,x=sp.symbols('h Y V r F x')
H=h**2
Vc=sp.solve(sp.Eq((1+Y)*H+h*V,r+Y**2/4),V)[0]
Ydot=sp.simplify(-Vc/h); X=H-r-Y
print("1. Ydot - [Y+(X+Y-Y^2/4)/H] =",sp.simplify(Ydot-(Y+(X+Y-Y**2/4)/H)))
Hdot=sp.simplify(2*h*(Y/2-2*H)/(-h)); print("   Hdot =",Hdot)
p=(r-F)/3; rdot=sp.simplify(-3*(r+p)*(-1)) # drho/dt=-3H(rho+P); d/dl = -(1/H) d/dt
print("   rdot =",sp.expand(rdot))
print("   Xdot - (4X+3Y+F-Ydot) =",sp.simplify(Hdot-sp.expand(rdot)-Ydot-(4*X+3*Y+F-Ydot)))
# 2. Numerical barrier test: random F = u(l) r with 0<=u<=1 (0<=P<=rho/3), random entry points in the region
rng=np.random.default_rng(7); bad=0; n=400
for k in range(n):
    c=rng.uniform(0,1,6); w=rng.uniform(0.5,4,6)
    u=lambda l:np.clip(0.5+0.5*np.sum(np.sin(w*l+6*c))/6*2,0,1)
    Y0=rng.uniform(1e-4,2); X0=rng.uniform(1e-4,2); r0=rng.uniform(0,50); H0=max(X0+r0+Y0,1.0001)
    r0=H0-X0-Y0
    def f(l,y):
        H_,r_,Y_=y; Fv=u(l)*r_
        return [4*H_-Y_,4*r_-Fv,Y_+(H_-r_-Y_**2/4)/H_]
    s=solve_ivp(f,(0,3),[H0,r0,Y0],rtol=1e-9,atol=1e-12,max_step=0.01)
    Hs,rs,Ys=s.y; Xs=Hs-rs-Ys
    if (Xs.min()<=0) or (Ys.min()<=0) or (Hs.min()<=1): bad+=1
print("2. random backward runs leaving the region: %d of %d"%(bad,n))
# 3. Stiff-phase necessary e-folds: L > (2/5) ln(1 + 5 D_R/(4 r_R))
for m,D,rR in ((5.43157422,1.39459,660),(20,.041677,49)):
    print("3. m=%s meV: L > %.6f"%(m,0.4*np.log(1+5*D/(4*rR))))
# 4. Counterexample to "rest" being unnatural when the field is heavy: start at rest with H<m in equilibrium
#    The barrier needs H>m. A field prepared at Y=F, V=0 below onset is outside its hypotheses.
print("4. barrier requires H>1 (H_J>m); for m=5.43 meV this is T above about 1970 GeV")
