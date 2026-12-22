"""Agent B replay of LAW-0419 (#891): the cubic locality bound and its causal example. Own code."""
import math, numpy as np
from scipy.integrate import quad, dblquad
from scipy.optimize import minimize_scalar
print("== 1. Coefficient of the vacuum bound |rho| <= C/(r-1)^3")
def coef(lam):
    b=lam; g=1-lam            # in units of (r-1)
    X=math.sqrt(2/5)/(6*math.pi*b**2.5)
    Y=X/g+math.sqrt(2/7)/(2*math.pi*b**3.5)
    return math.sqrt(X*Y)
print(" lambda=.85: C = %.10f (A: 0.1564715572)"%coef(.85))
m=minimize_scalar(coef,bounds=(.01,.99),method='bounded')
print(" best lambda %.4f gives C = %.6f (small gain available)"%(m.x,m.fun))
print(" bound at r=4: %.6f (A: .005796)"%(coef(.85)/27))
print("== 2. Causal two-station example, midpoint restart of the running-mean weight")
w=lambda u:-math.log(u)
f=lambda u: w(u)-(-math.log(2*u) if u<.5 else -math.log(2*u-1))
V=quad(lambda u:f(u)**2,0,1,points=[.5],limit=400)[0]
m1=quad(lambda u:u*f(u),0,1,points=[.5],limit=400)[0]
print(" V = %.6f (pi^2/12 = %.6f), first moment = %.6f (A: -1/8)"%(V,math.pi**2/12,m1))
# f is piecewise: on [0,.5) it is log 2; on (.5,1] it is log((2u-1)/u)
for r in (2,4,8):
    k=lambda u,v:f(u)*f(v)*r/(r*r-(u-v)**2)
    tot=0
    for (a,b) in ((0,.5),(.5,1)):
        for (c,d) in ((0,.5),(.5,1)):
            tot+=dblquad(lambda v,u:k(u,v),a,b,c,d,epsabs=1e-13,epsrel=1e-11)[0]
    rho=tot/(math.pi*V)
    print(" r=%d: rho = %.10f ; leading -2 m1^2/(pi V r^3) = %.10f ; bound %.6f"%(r,rho,-2*m1*m1/(math.pi*V*r**3),min(1,coef(.85)/(r-1)**3)))
print(" A: r=2 -.00165212717, r=4 -.0001930123728, r=8 -.00002374553487")
print("== 3. Kernel of the finite-band test: (x - sin x)/x^2 in (0, 1/2], >= 3/16 on [2,4]")
xs=np.linspace(1e-6,200,400001); k=(xs-np.sin(xs))/xs**2
print(" max %.6f, min on [2,4] %.6f"%(k.max(),k[(xs>=2)&(xs<=4)].min()))
