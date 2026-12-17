"""Jordan equations. All scalars continuous, normalized densities in 3 M^2 m^2."""
import numpy as np
from math import expm1,pi, sqrt,exp,log
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.optimize import brentq
from heat import family
from functools import lru_cache
M=2.435e18
H0=1500**2/(sqrt(3)*M)
target=0.4374643e-9
levels=[.005,.155,1.,10.,50.,100.,131.7,140.,159.5,170.,200.,250.,300.]
@lru_cache(None)
def bath(mode=0,width=.12):
    # Match a single dimensionless trace f=d(P/T^4)/d ln T through both crossings.
    ew=family({1:'high',-1:'low'}.get(mode,'base'))
    t=np.linspace(140,170,6001)
    r,F,A,U,S=ew(t).T
    low=np.geomspace(.005,140,30001)
    a,b,c,d=np.polynomial.polynomial.polyval(np.log(np.maximum(low,.12)),np.loadtxt('gstar.csv',delimiter=',',skiprows=1))
    f=4*c/(c+d)*a/b*pi*pi/30
    def smooth(z):
        z=np.clip(z,0,1)
        return z**3*(10-15*z+6*z*z)
    z=smooth(np.log(low/80)/log(140/80))
    f=f*(1-z)+(F[0]/140**4+(U[0]/A[0]/140**3-4*F[0]/140**4)*np.log(low/140))*z
    f*=smooth(np.log(low/.03)/log(4))
    x=np.log(low)
    # Smooth pressure correction matching both the low-g limit and absolute EW pressure.
    v=smooth(np.log(low/.08)/log(4))*(1-smooth(np.log(low/20)/log(4)))
    def prim(y):return cumulative_simpson(y,x=x,initial=0)
    p0=10.75*pi*pi/90
    k=((r[0]-F[0])/140**4/3-p0-prim(f)[-1])/prim(v)[-1]
    f+=k*v
    p=p0+prim(f)
    hot=np.geomspace(170,2500,20001)
    T,w,dw,g,dg,_,_=np.loadtxt('sm.csv',delimiter=',',skiprows=1).T
    x=np.log(hot/170)
    fh=CubicSpline(np.log(T/170),g*pi*pi/30*(1-3*w+mode*3*dw))(x)
    z=np.clip(x/width,0,1)
    z=z*z*(3-2*z)
    fh=fh*z+(1-z)*(F[-1]/170**4+(U[-1]/A[-1]/170**3-4*F[-1]/170**4)*x)
    ph=(r[-1]-F[-1])/170**4/3+prim(fh)
    ts=np.r_[low[:-1],t,hot[1:]]
    bs=np.r_[((3*p+f)*low**4)[:-1],r,((3*ph+fh)*hot**4)[1:]]
    tr=np.r_[(f*low**4)[:-1],F,(fh*hot**4)[1:]]
    assert min(np.diff(bs))>0
    trace=CubicSpline(bs,tr)
    cs=(1-trace(bs,1))/3
    assert min(cs)>0 and max(cs)<1
    return trace,CubicSpline(bs,ts),CubicSpline(ts,bs),[k,min(tr/bs),max(tr/bs),min(cs),max(cs)]
