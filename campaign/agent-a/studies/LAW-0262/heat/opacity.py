from math import pi,exp,sqrt,log
import numpy as np
from scipy.special import k1,roots_laguerre
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
g=106.75
h=pi*sqrt(g/90)
f2=2.435e18*.938272
alpha=.06
gs=4*pi*alpha
p0=gs**3*log(2.25/gs)/(64*pi**5)
free=43/7*(10.75/g)**(1/3)
m=6000.
def table(n):
    # f² <Γ>/T³
    x,w=roots_laguerre(n)
    q=np.geomspace(1e-3,60,800)
    ans=[]
    for r in q:
        u=x+2*r
        a=(r/u)**2
        b=np.sqrt(1-4*a)
        aa=36*u**4*b*k1(u)*(gs/(9*pi))*a*np.arctanh(b)
        t=x+r
        a=(r/t)**2
        cg=192*t**4*(1-a)*k1(t)*(gs/(192*pi))*a*(4*a-a*a-3-2*np.log(a))
        ans.append((w*np.exp(x))@(aa+cg)/(16*pi**2))
    interp=PchipInterpolator(np.log(q),np.log(ans))
    return lambda z:exp(float(interp(log(max(z,.001))))) if z<60 else 0.
def coeff(z,mode,scale):
    if mode=='glu':return p0
    if mode=='off':return 0.
    return p0*z**4/(1+z**4)+scale*Q(z)
Q=table(128)
