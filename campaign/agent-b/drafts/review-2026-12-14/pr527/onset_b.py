# Agent B: how much free oscillation does a smooth trace leave at onset, and when is preparation adiabatic?
# Linear scalaron equation in A's variables (x = m t, Y = Phi-1, radiation h = 1/(2x)):
#   Y'' + 3 h Y' + Y = F,   F = eps * h^2   (trace / (3 M^2 m^2), eps = 1-3w)
import numpy as np
from scipy.integrate import solve_ivp
def run(F,h,x0,x1,y0,v0):
    s=solve_ivp(lambda x,y:[y[1],F(x)-y[0]-3*h(x)*y[1]],(x0,x1),[y0,v0],rtol=1e-10,atol=1e-14,method='DOP853',dense_output=True)
    xs=np.linspace(x1-2*np.pi,x1,400); Y=s.sol(xs)[0]-F(xs); V=s.sol(xs)[1]
    return np.sqrt(np.max(Y**2+V**2))*x1**0.75   # comoving amplitude of the free oscillation
h=lambda x:1/(2*x)
print("A. smooth hot-plasma trace (constant eps), field starts at rest at x0 = Y=0:")
for x0 in (1e-2,1e-4,1e-6):
    A=run(lambda x:1/(4*x**2),h,x0,400.,0.0,0.0)
    print("   x0=%.0e (%.1f e-folds before H=m): A/eps = %.2f"%(x0,0.5*np.log(0.5/x0),A))
A=run(lambda x:1/(4*x**2),h,1e-6,400.,0.5*np.log(1e-6)*-1*0+(-0.5*np.log(0.5/1e-6))*1.0+0,0.0)
print("   same, but started at the tuned value Y0=-(1/2)ln(0.5/x0)*... : A/eps = %.3f"%A)
# B. Preparation with H always below m: a reheating-like trace that switches off smoothly over ~1 e-fold
print("B. trace switching from w=0 to w=1/3 (eps 1 -> 0) over one e-fold, starting at H/m = h0, field prepared at equilibrium:")
for h0 in (1.0,0.3,0.1,0.05,0.03,0.02):
    x0=1/(2*h0)
    N=lambda x:0.5*np.log(x/x0)
    sw=lambda x:0.5*(1-np.tanh((N(x)-1.5)/0.35))
    F=lambda x:sw(x)*h(x)**2
    A=run(F,h,x0,x0+400.,F(x0),0.0)
    print("   h0=H/m=%.2f: free amplitude %.2e"%(h0,A))
# Required comoving amplitude for all of dark matter at 5.43 meV (from prep_b: |Y| ~ 2e-6 at H=m)
print("C. Required amplitude at H=m for all dark matter at 5.43 meV: about 2e-6 (prep_b.out)")
print("B2. same switch, field prepared on the second-order adiabatic solution (Y=F-F''-3hF', V=Y'):")
def dd(f,x,k=1e-4):
    e=k*x; return (f(x+e)-f(x-e))/(2*e),(f(x+e)-2*f(x)+f(x-e))/e**2
for h0 in (1.0,0.3,0.1,0.05,0.03):
    x0=1/(2*h0); N=lambda x:0.5*np.log(x/x0)
    F=lambda x:0.5*(1-np.tanh((N(x)-2)/0.35))*h(x)**2
    Yad=lambda x:F(x)-dd(F,x)[1]-3*h(x)*dd(F,x)[0]
    A=run(F,h,x0,x0*np.exp(9)+40,Yad(x0),dd(Yad,x0)[0])
    print("   max H/m=%.2f (T_max/T(H=m)=%.2f): free amplitude %.2e"%(h0,np.sqrt(h0),A))
