"""Numerical expanding bag and a separate acoustic diagnostic."""
from budget import H, m0, B, alpha, g, f, share, mSudden
from math import sqrt, exp, asinh, sinh
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar

h,m,b,a,G,fs,e,step=map(float,(H,m0,B,alpha,g,f,share,mSudden))
nu=m/(1000*h*b)
def out(label,*values):
    print(label,*(f'{x:.10g}' for x in values))
def evolve(q,start=-17,end=5,tol=1e-10,delay=0):
    r=sqrt(a)
    b2=sinh(asinh(r)+2*r*start/b/sqrt(1+a))/r
    assert b2>0
    def dyn(x,y):
        R,u,v=y
        t,l=exp(x),exp(10*(x-delay))
        U,W=(1-q)*exp(-t),q*exp(-l)
        E=sqrt((R+a*(U+W))/(1+a))/b
        return (-4*E*R+a*(t*U+10*l*W),v,nu**2*(U+W-u)-3*E*v)
    z=solve_ivp(dyn,(start,end),(1/b2**2,1,0),method='DOP853',
                rtol=tol,atol=tol*1e-4)
    assert z.success
    R,u,v=z.y[:,-1]
    E=sqrt(R/(1+a))/b
    return (step/m)**2*((1+a)/R)**.75*(u*u+((v+1.5*E*u)/nu)**2)

base=evolve(e)
for start,end,tol in [(-17,5,1e-10),(-19,7,2e-12)]:
    y=evolve(e,start,end,tol)
    out('expanding_share start end tolerance yield',e,start,end,tol,y)
    assert abs(y/base-1)<.001
out('relative_error_above_one_percent',int(abs(base-1)>.01))
if abs(base-1)>.01:
    fit=brentq(lambda q:evolve(q)-1,.03,.07)
    out('exploratory_refit check',fit,evolve(fit,-19,7,2e-12))
# Exploratory common delay stress. Scale factors differ at the release times.
for lag in (-1,0,1):
    out('delay_beta_t original_share_yield',lag,evolve(e,delay=lag))

def sound(q,rate):
    z=q*a
    k=z*z/(.73+.083*sqrt(z)+z)/(1+a)
    if not k:return 0
    tau=(8*3.141592653589793)**(1/3)/(b*rate*sqrt(.75*k))
    return 2.65e-6/(b*rate)*k*k*(100/G)**(1/3)*(1-1/sqrt(1+2*tau))

def shape(x):
    return x**3*(7/(4+3*x*x))**3.5
Y=sound(1,1)
S=sound(1-e,1)
F=sound(e,10)
out('primary_Hz previous_height new_height ratio',fs,Y,S,S/Y)
out('secondary_Hz new_height underlying_tail ratio',10*fs,F,S*shape(10),F/(S*shape(10)))
combined=lambda x:S*shape(x)+F*shape(x/10)
peak=minimize_scalar(lambda x:-combined(x)/S,bounds=(.9,1.1),method='bounded',options={'xatol':1e-11})
out('combined_peak_Hz height',peak.x*fs,combined(peak.x))
assert abs(peak.x-1)<1e-5 and F<S*shape(10)

# Exploratory, same four-year instrument model as LAW-0246.
import numpy as np
from math import pi
from scipy.integrate import simpson
def noise(f):
    # Robson, Cornish and Liu Eqs. (10)-(14)
    L=2.5e9
    x=2*pi*f*L/299792458
    P=(1.5e-11)**2*(1+(.002/f)**4)
    A=(3e-15)**2*(1+(.0004/f)**2)*(1+(f/.008)**4)
    Sn=10/(3*L**2)*(P+2*(1+np.cos(x)**2)*A/(2*pi*f)**4)*(1+.6*x**2)
    Sc=9e-45*f**(-7/3)*np.exp(-f**.138-221*f*np.sin(521*f))*(1+np.tanh(1680*(.00113-f)))
    return 2*pi**2/3*f**3*(Sn+Sc)/(1e5/3.0856775814913673e22)**2
def scores(n):
    hz=np.geomspace(.0001,.1,n)
    ref=Y*shape(hz/fs)
    alt=combined(hz/fs)
    w=noise(hz)
    return np.array([sqrt(4*31557600*simpson((a/w)**2,x=hz)) for a in (ref,alt,ref-alt,F*shape(hz/(10*fs)))])
s=scores(16001)
assert max(abs(scores(8001)/s-1))<.001
out('design_proxy_reference alternative difference fast_only',*s)
