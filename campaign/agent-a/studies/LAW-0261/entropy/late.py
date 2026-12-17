"""Conditional constant-entropy transfer. All temperatures in MeV."""
from pathlib import Path
from functools import lru_cache
from math import exp, log, sqrt
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.special import roots_laguerre

nu=5.25
gh=106.75
fit=np.loadtxt(Path(__file__).with_name('gstar.csv'),delimiter=',',skiprows=1)
cy=8/7*(11/4)**(4/3)
def factor(n):
    y=(4/11)**(1/3)*(n/3)**.25
    s=2+nu*y**3
    return 1-2/s,cy/2*s**(4/3)
def weight(b):
    return (1-b)**(4/3)/2**(1/3)+b**(4/3)/nu**(1/3)
def ideal(w,u):
    b,c=factor(3)
    return c*(w*weight(b)+u/gh**(1/3))
@lru_cache(None)
def eos(shift=0,n=4001):
    # Entropy first, integrate once for pressure. Clock is inverse scale q.
    T=np.geomspace(.00001,1e7,n)
    t=np.log(T)
    g=np.zeros(n)+2+nu
    k,d=roots_laguerre(64 if n==4001 else 96)
    for m,dof,sg in [(.511,4,1),(105.66,4,1),(135,1,-1),(139.57,2,-1),
                     (496,4,-1),(548,1,-1),(775,9,-1),(940,8,1)]:
        e=np.hypot(k,m/T[:,None])
        h=k**2*(e+k*k/(3*e))*np.exp(k-e)/(1+sg*np.exp(-e))
        g+=dof*45/(4*np.pi**4)*(h@d)
    a,b,c,d=np.polynomial.polynomial.polyval(np.log(np.maximum(120,T)/1000),fit)
    s=a/b/(1+c/d)
    z=np.clip((T-120)/20,0,1)
    g+=z*z*(3-2*z)*(s-g)
    g+=shift*(g-10.75)*np.exp(-.5*(np.log(T/170)/.35)**2)
    # P=(pi^2/90)*p*T^4, rho=(pi^2/30)*r*T^4
    p=(g[0]*T[0]**4+cumulative_simpson(4*g*T**4,x=t,initial=0))/T**4
    r=(4*g-p)/3
    assert np.all(np.diff((g-nu)*T**3)>0)
    assert np.all(np.diff(r*T**4)>0) and np.min((r+g)/np.gradient(r*T**4,t)*T**4)>0
    spl=[PchipInterpolator(t,a) for a in [g,r]]
    inv=[PchipInterpolator(np.log(T*x**(1/3)),t,extrapolate=False) for x in [g,g-nu]]
    def degrees(T):
        return tuple(float(f(log(T))) for f in spl)
    def temp(q,em=False):
        return exp(float(inv[em](log(q))))
    return degrees,temp

def split(q,b,temp,degrees):
    if b is None:
        t=temp(q)
        return t,t,degrees(t)[1]*t**4
    t=temp(q*(1-b)**(1/3),True)
    tn=q*(b/nu)**(1/3)
    return t,tn,(degrees(t)[1]-nu)*t**4+nu*tn**4

def model(w,u,ref=2.3,shift=0,n=4001,endpoint=0,visible=3.044,mirror=3.0):
    assert 0<=w<=1 and u>=0 and 1.5<=ref<=3.5
    degrees,temp=eos(shift,n)
    # q = T_v g_sv^(1/3) before neutrino decoupling, then continued as 1/a.
    x=w**.25
    A=u/gh**(1/3)
    if endpoint:
        tv=endpoint*1000
        gv,rv=degrees(tv)
        A=u*rv/gv**(4/3)
        if w:
            tm=brentq(lambda t:degrees(t)[1]*t**4-w*rv*tv**4,.01,tv)
            x=(degrees(tm)[0]/gv)**(1/3)*tm/tv
    b0,C=factor(visible)
    if w==0:
        return dict(Delta=A*C,ax=A*C,copy=0.,x=x)
    def H(q,bm=None,bv=None):
        return sqrt((split(q,bv,temp,degrees)[2]+split(q*x,bm,temp,degrees)[2]+A*q**4)/10.75)
    # Initially all thermal. Locate the colder bath's crossing first.
    def root(f,lo,hi):
        return brentq(f,lo,hi,xtol=1e-11)
    qm=root(lambda q:temp(q*x)**5/ref**3-H(q),.5/x,600/x)
    tm=temp(qm*x)
    bm=nu/degrees(tm)[0]
    qv=root(lambda q:temp(q)**5/ref**3-H(q,bm),.3,qm*1.001)
    tv=temp(qv)
    bv=nu/degrees(tv)[0]
    def nf(q):
        t,tn,_=split(q*x,bm,temp,degrees)
        return (t**5+tn**5)/(2*.8**3)-H(q,bm,bv if q<qv else None)
    qn=root(nf,.03/x,qm)
    tn=split(qn*x,bm,temp,degrees)[0]
    # Stress the partial neutrino reheating correction independently.
    b=bm+factor(mirror)[0]-factor(3)[0]
    e=weight(b)
    # Counterpart temperature at the two QCD proxy crossings.
    Q=155*degrees(155)[0]**(1/3)
    tcold=split(Q*x,bm if Q<qm else None,temp,degrees)[0]
    thot=temp(Q/x)
    return dict(Delta=C*(A+x**4*e),ax=C*A,copy=C*x**4*e,x=x,
                TprimeD=tm,TD=tv,TprimeN=tn,Xn=1/(1+exp(1.2933/tn)),
                TprimeAt155=tcold,Tat155prime=thot,b=b,copyCoeff=C*e)
def late(w,u):
    return model(w,u)['Delta']

if __name__=='__main__':
    def out(*s):print(' '.join(v if isinstance(v,str) else '%.10g'%v for v in s))
    out('w',*model(.004,.0094),'old','change','fine-minus-main')
    for w in [0.,1e-6,1e-5,.0001,.001,.0032,.004,.01,.02,1.]:
        u=.0094
        r=model(w,u)
        old=7.44720466*w+2.85792356*u
        fine=model(w,u,n=8001)['Delta']
        out(w,*r.values(),*(['-']*8 if w==0 else []),old,r['Delta']-old,fine-r['Delta'])
        assert abs(fine-r['Delta'])<1e-5
        if w==1:assert abs(r['TprimeD']-r['TD'])<1e-7
    assert late(0,0)==0 and late(.004,0)>0 and late(0,.0094)>0
    out('ideal common split Kmirror Kaxion',ideal(1,0),ideal(0,1))
    assert abs(ideal(1,0)-cy-3)<1e-12
    assert abs(ideal(0,1)-43/7*(10.75/gh)**(1/3))<1e-12
    b,C=factor(3.044)
    assert abs(C*weight(b)-cy-3.044)<1e-12
    out('w Tref shift visible mirror endpoint_GeV Delta x TprimeD Xn')
    for w in [1e-6,.0032,.004,.01,.02]:
        for a,b,c,d,E in [(2.3,0,3.044,3,0),(1.5,-.08,3.044,3,0),(3.5,.08,3.044,3,0),
                          (2.3,-.08,3.044,3,0),(2.3,.08,3.044,3,0),(2.3,0,3,3,0),
                          (2.3,0,3.044,3.044,0),(2.3,0,3.044,3,200),(2.3,0,3.044,3,50)]:
            r=model(w,.0094,a,b,visible=c,mirror=d,endpoint=E)
            out(w,a,b,c,d,E,r['Delta'],r['x'],r['TprimeD'],r['Xn'])
