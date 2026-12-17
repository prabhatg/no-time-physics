import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
p=.0086543123993
r=1-2*p
c=p/r
v0=1.003
x0=c*(v0**3-1)
eref=np.array([x0,v0**2*(x0+3*v0*(v0-1))])
span=np.log(2)/4
I=np.eye(8)
J=np.block([[np.zeros((4,4)),np.eye(4)],[-np.eye(4),np.zeros((4,4))]])
def mix(scale):
    if scale==50:return np.array([5.,27.])*50/32
    return scale*eref
def bg(t,scale):
    B=np.exp(t)
    load=mix(scale)/B**4
    y=(1+load/3)**.25
    for i in range(10):
        x=c*(np.sum(y**3)-2)
        j=6*y-3+2*load/y**3
        b=3*c*y*y/j
        z=x+3*y*(y-1)-load/y**2
        y=y-(z-b@z/(1+b.sum()))/j
    x=c*(np.sum(y**3)-2)
    P=load/y**2
    j=6*y-3+2*P/y
    b=3*c*y*y/j
    xp=-4*(b@P)/(1+b.sum())
    n=y+(-4*P-xp)/j
    H=np.sqrt(x/3)
    assert min(y.real)>0 and min(n.real)>0
    assert np.max(abs(x+3*y*(y-1)-P)/(1+P.real))<1.e-12
    return B,H,xp/6,y,n,p*load/y**4
