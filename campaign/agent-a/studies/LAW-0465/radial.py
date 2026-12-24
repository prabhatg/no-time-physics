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
    r0=1.e-3
    r=np.linspace(r0,outer,points)
    f=(1+np.exp(2*sqrt(b)*(r-R)))**(-.5)
    def ode(r,Y):
        y,p=Y
        return np.array([p,b*y*((1-y*y)*(1-3*y*y)-t)-2*p/r])
    def bc(left,right):
        # Regular series in the value at r0, avoiding singular mesh refinement.
        y=left[0]
        g=b*y*((1-y*y)*(1-3*y*y)-t)
        gp=b*(1-12*y*y+15*y**4-t)
        return [left[1]-r0*g*(1/3-r0*r0*gp/45),right[0]]
    seed=solve_bvp(ode,bc,r,[f,-sqrt(b)*f*(1-f*f)],tol=1.e-5,max_nodes=50000)
    assert seed.success,(t,seed.message)
    sol=solve_bvp(ode,bc,seed.x,seed.y,tol=eps,max_nodes=50000)
    assert sol.success,(t,eps,sol.message)
    x=np.linspace(0,outer,16001)
    y,dy=sol.sol(np.maximum(x,r0))
    f0,p0=sol.sol(r0)
    y[x<r0]=f0+.5*p0/r0*(x[x<r0]**2-r0**2)
    dy[x<r0]=p0*x[x<r0]/r0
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
    z=3*y*y-2
    bump=np.maximum(0,4*z*(1-z))**4
    tangent=.25*integral(y*y*(1-y*y)**2*bump)
    return np.array([w,Q,E,E/Q,half,half/R,2*G/(3*E),tangent])
def out(*args):print(*(f'{x:.10g}' if isinstance(x,(float,np.floating)) else x for x in args))
def state(x):
    W=1.5-2*x+1.5*x*x
    w=np.sqrt(W)
    B=4*x-6*x*x
    D=4*W-B
    return W,B,D,x*w,(1.5-1.5*x+x*x)/w
def band(x):
    W,B,D,j,h=state(x)
    return np.sqrt(B/2-B*B/(16*W)),B/(4*np.sqrt(W))
def growth(x,k):
    W,B,D,_,_=state(x)
    return np.sqrt(np.maximum(0,2*k*k*(B-k*k)/(2*k*k+D+np.sqrt(D*D+16*W*k*k))))
def cell(x):
    return state(x)[3]*(2*pi/band(x)[0])**3
xc=(3-sqrt(5))/2
