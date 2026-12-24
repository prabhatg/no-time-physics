"""Regular center solve on the S=0 branch, from LAW-0465/radial.py."""
from math import sqrt,pi
import numpy as np
from scipy.integrate import solve_bvp,simpson,quad
from scipy.optimize import brentq
b=.5
def lump(t,eps,points):
    w=sqrt(1+b*t)
    R=1/(sqrt(b)*t)
    outer=R+(34 if points==401 else 45)/sqrt(b*(1-t))
    r0=1.e-3
    r=np.linspace(r0,outer,points)
    core=sqrt((2+sqrt(1+3*t))/3)
    f=core*(1+np.exp(2*sqrt(b)*(r-R-.20)))**(-.5)
    def ode(r,Y):
        y,p=Y
        return np.array([p,b*y*((1-y*y)*(1-3*y*y)-t)-2*p/r])
    def bc(left,right):
        # Regular series in the value at r0, avoiding singular mesh refinement.
        y=left[0]
        g=b*y*((1-y*y)*(1-3*y*y)-t)
        gp=b*(1-12*y*y+15*y**4-t)
        return [left[1]-r0*g*(1/3-r0*r0*gp/45),right[0]]
    seed=solve_bvp(ode,bc,r,[f,-sqrt(b)*f*(1-(f/core)**2)],tol=1.e-5,max_nodes=50000)
    assert seed.success,(t,seed.message)
    sol=solve_bvp(ode,bc,seed.x,seed.y,tol=eps,max_nodes=50000)
    assert sol.success,(t,eps,sol.message)
    return w,sol
def out(*xs):print(*(f'{x:.10g}' if isinstance(x,(float,np.floating)) else x for x in xs))
