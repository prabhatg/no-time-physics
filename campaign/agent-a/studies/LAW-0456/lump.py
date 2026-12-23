"""Radial Q-balls in units v=mu=1. Solve at fixed frequency, check fixed-Q variational identity."""
from math import sqrt,pi
import numpy as np
from scipy.integrate import solve_bvp,simpson,quad
from scipy.optimize import brentq
b=.5
def lump(t,eps,points):
    w=sqrt(1+b*t)
    R=1/(sqrt(b)*t)
    outer=R+(34 if points==401 else 45)/sqrt(b*(1-t))
    r=np.linspace(0,outer,points)
    f=(1+np.exp(2*sqrt(b)*(r-R)))**(-.5)
    def ode(r,Y):
        y,p=Y
        return np.array([p,b*y*((1-y*y)*(1-3*y*y)-t)])
    def bc(left,right):
        return [left[1],right[0]]
    sol=solve_bvp(ode,bc,r,[f,-sqrt(b)*f*(1-f*f)],S=np.diag([0.,-2.]),tol=eps,max_nodes=50000)
    assert sol.success,sol.message
    x=np.linspace(0,outer,16001)
    y,dy=sol.sol(x)
    assert y[0]>.1 and y.min()>-1e-7 and max(dy)<1e-7
    def integral(u):
        return 4*pi*simpson(u*x*x,x=x)
    Q=w*integral(y*y)
    G=.5*integral(dy**2)
    V=.5*integral(y*y*(1+b*(1-y*y)**2))
    T=w*Q/2
    E=G+V+T
    # Dilation F(r/lambda), Q held fixed: E=lambda*G+lambda^3 V+T/lambda^3
    assert abs(G+3*(V-T))/E<1.e-6 and 6*V+12*T>0
    half=brentq(lambda x:sol.sol(x)[0]-y[0]/sqrt(2),0,outer)
    return np.array([w,Q,E,E/Q,half,half/R,2*G/(3*E)])
for t in [.08,.15,.30,.5,.7,.85,.92]:
    A=lump(t,1e-6,401)
    B=lump(t,1e-8,801)
    assert np.allclose(A,B,rtol=2e-6,atol=0)
    print('eps w Q E E/Q Rhalf R/Rthin fraction_above_wQ',t,*B)
print('continuum mass, thin tension',sqrt(1+b),sqrt(b)/4)
for c in [0,4]:
    ratio=quad(lambda x:2*(1-x)*sqrt(1+c*x*(1-x)**2),0,1)[0]
    print('matched wall c, tension ratio',c,ratio)
# A constant-density interior of fixed charge. Compare sound and binding.
for a in [.25,.5,1]:
    s=a/(a+1)
    assert abs((1-s)/(2*s)-1/(2*a))<1e-12
    print('b,cs2,chi,bulk_mass_fraction',a,s,1/(2*a),1/sqrt(1+a))
