"""Agent B, LAW-0199 review. Independent numpy check of the soft light speed
c^2 = 5<d_x^2 v_y^2/x^5>/<d_x^2/x^5> for separable K=1+sum f(p_i), and two questions:
(1) does the eta=0 defect close logarithmically under refinement (continuum log)?
(2) over the whole separable class, how fast must charged modes move for c=1?"""
import numpy as np, sys
from scipy.optimize import minimize
def rounded(W,L,eta):
    a=2*np.pi/W; t=2*np.pi*np.arange(L)/L
    z=3*(2+np.cosh(a))/(2+np.cos(t)); h=np.arccosh(z-2)
    dz=3*(2+np.cosh(a))*np.sin(t)/(2+np.cos(t))**2       # dz/dt
    hp=dz/np.sqrt((z-2)**2-1+1e-300)                       # dh/dt
    hp[0]=0.0
    s=np.sin(t/2); c=np.cos(t/2)
    f=(h*h+eta*s**8)/a**2-1
    d=(2*h*hp+eta*4*c*s**7)/a                               # df/dp = (1/a^2)(dF/dt)*a
    return f,d
def speeds(f,d):
    X=1+f[:,None,None]+f[None,:,None]+f[None,None,:]
    dx2=(d**2)[:,None,None]; dy2=(d**2)[None,:,None]; dz2=(d**2)[None,None,:]
    x5=X**2.5
    num=(dx2*dy2/(4*X)/x5).mean(); den=(dx2/x5).mean()
    c=np.sqrt(5*num/den)
    v=np.sqrt((dx2+dy2+dz2)/(4*X))          # full 3D group speed
    vax=np.sqrt(d**2/(4*(1+f)))             # single-axis group speed
    return c,v.max(),vax.max()
