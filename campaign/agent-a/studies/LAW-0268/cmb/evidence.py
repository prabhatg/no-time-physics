import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import CubicSpline
from math import log,sqrt
def show(label,*vs):print(label,*['%.9g'%v for v in vs])
x,p,q,c=np.loadtxt('spectrum.csv',delimiter=',').T
P=CubicSpline(x,np.log(p))
Q=CubicSpline(x,q)
C=CubicSpline(x,c)
target=.0874414
Y=log(1e8)
def delay(y,w):return y*(1/(3*(1+w))-.25)
def predict(s,h=0):
    k=s-target
    assert np.max(k)+h<x[-1] and np.min(k)-h>x[0]
    if h:
        a=(P(k+h)-P(k-h))/(2*h)
        b=(P(k+h)+P(k-h)-2*P(k))/h**2
    else:
        a=P(k,1)
        b=P(k,2)
    return np.exp(P(k)),1+a,b,Q(k),C(k)
def rows(w,r,early=0.):
    y=np.log(r)
    s=delay(y,w)+early
    show('w R pre_s s k Nstar power_tilt_running_angle_corr ns04 a04',w,r,early,s,s-target,33.0203971-s,*predict(s),*predict(s,.4)[1:3])
for w in [0.,.05,.33,1/3]:
    for r in [1,3,10,100,1e4,1e6,1e8]:rows(w,r)
rows(.05,5e7,log(2)/12)
rows(.33,5e7,log(2)/12)
# Model-dependent likelihood stress. Omega_th h² ~ N(.12,.012²), independent.
def dark(rmax,n):
    x,a=leggauss(n)
    r=(1+x)*rmax/2
    sigma=sqrt(.012**2+.0012**2)
    return np.array([a@np.exp(-.5*(.12*(r+v)/sigma)**2)/2 for v in (0,.001508)])
def score(w,d,n=72,h=0,early=False,ymax=Y,rate=.0,Aprior=0.):
    x,a=leggauss(n)
    # truncated Gaussian or discrete empirical pressure distribution
    if d:
        mu=w+3*d*x
        wx=a*np.exp(-4.5*x*x)
    else:
        mu=np.atleast_1d(w)
        wx=np.ones_like(mu)
    weights=wx[:,None]*a[None,:]
    weights/=weights.sum()
    y=(x+1)*(ymax-(log(2) if early else 0))/2
    s=delay(y,mu[:,None])+(log(2)/12 if early else 0.)
    pow,t,b,rho,corr=predict(s,h)
    # Gaussian surrogates use Planck 2018 TT TE EE lowE lensing with running
    ns=np.exp(-.5*((t-.9641)/.0044)**2)
    al=np.exp(-.5*((b+.0045)/.0067)**2)
    am=np.exp(-.5*(np.log(pow*10)-3.047)**2/(.015**2+Aprior**2))
    iso=((rho*1.50*.001508)**2/(pow*1e-9))
    beta=iso/(1+iso)
    assert beta.max()<1e-6 and np.max(abs(corr))<.1
    d0,d1=dark(rate,n)
    dm=.5*(d0+d1*(beta<.038))
    test=ns*al*dm
    return np.array([np.sum(z*weights) for z in (ns,al,dm,test,test*am)])
def compare(name,**kw):
    rr=score(.33,.01,**kw)
    oo=score(.05,.05,**kw)
    if name=='remnants':rr=score(.33,.01)
    show(name+'_rad',*rr)
    show(name+'_osc',*oo)
    show(name+'_BF',*(rr/oo))
    return rr/oo
print('columns tilt running DM_iso product product_with_power')
compare('base',n=72)
compare('dense',n=144)
compare('short',ymax=log(100))
compare('wide',h=.4)
compare('early',early=True)
compare('remnants',rate=.2)
compare('amplitude',Aprior=.05)
# Measured pressure integrated only over the available local window.
from pathlib import Path
def lattice(tag):
    root=Path('../lattice')
    t,e,w,n=np.loadtxt(root/(tag+'.csv'),delimiter=',',usecols=(0,1,2,15),unpack=True)
    assert np.all(np.diff(n)>0) and t[0]==0 and n[-1]<2e-7
    d=np.trapezoid(3*(1+w),n)
    s=n[-1]-.25*d
    assert abs(s)<n[-1]
    short=np.loadtxt(root/(tag+'.log'))[3]
    early=0 if tag in ('fall','half') else log(2)/12
    low=early+s
    show(tag+'_duration_dY_s_w',t[-1],d,s,short)
    # Visible radiation for the entire subsequent history.
    show(tag+'_to_radiation_s_power_ns_running',low,*predict(low)[:3])
    # Illustrative constant pressure stress using this window, including its cost once.
    full=low+delay(Y-12*early-d,short)
    show(tag+'_persist_s_N_power_ns_running',full,33.0203971-full,*predict(full)[:3])
    return short
observed=[lattice(name) for name in ('base','step','late')]
for means in (observed[:2],observed[2:],observed[::2]):
    l=score(np.array(means),None,early=True,n=144)
    show('pressure_stress_radBF',*(score(.33,.01,early=True,n=144)/l))

launch=[lattice(name) for name in ('fall','half')]
for means in (launch[:1],launch[1:],launch):
    l=score(np.array(means),None,n=144)
    show('launch_stress_radBF',*(score(.33,.01,n=144)/l))
