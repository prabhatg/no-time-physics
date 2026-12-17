from cold import normal,crit,sig,show
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from math import pi,sin
import numpy as np
from functools import lru_cache

@lru_cache(None)
def cold(d,X=550):
    def grad(t):
        return sin(t)*(1-sin(.5*t)**4)
    def ode(x,y):return (y[1],-grad(y[0])-7*y[1]/(6*x))
    t=pi-d
    grid=np.linspace(.8*X,X,401)
    s=solve_ivp(ode,(1e-5,X),(t,-grad(t)*1e-5*6/13),t_eval=grid,
                method="DOP853",rtol=5e-10,atol=2e-13)
    assert s.success
    th,v=s.y
    u=2*np.sin(th/2)**2
    E=u-u**3/12+v*v/2
    assert np.all(E<4/3)
    # invert E=U-U³/12 via U=4sin(alpha), E=4sin(3alpha)/3
    w=4*np.sin(np.arcsin(3*E/4)/3)
    amp=2*np.arcsin(np.sqrt(w/2))
    z,g=roots_legendre(48)
    y=(z[:,None]+1)*pi/4
    a=2*np.sin(.5*amp*np.sin(y))**2
    J=(g@(np.sqrt(2*(E-a+a**3/12))*np.cos(y)))*amp/2
    return normal(4)[1]*np.trapezoid(J*grid**(7/6),x=grid)/(.2*X)
if __name__=="__main__":
    d=brentq(lambda x:cold(x)-1,.012,.06,xtol=1e-8)
    h=1e-5
    slope=(cold(d-h)-cold(d+h))/(2*h)
    show('flat detuning fraction Ffine slope maximum-transfer-ratio rms-if-1pct allowed-rms',d,cold(d),cold(d,1100),slope,crit/slope,sig*slope/100,sig*crit)
