from math import log,pi
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import logsumexp,log_ndtr
from numpy.polynomial.legendre import leggauss
from pathlib import Path
import sys
sys.path.insert(0,str(Path('../transport').resolve()))
from rate import gstar
x,p,ang,cr=np.loadtxt('spectrum.csv',delimiter=',').T
P=CubicSpline(x,np.log(p))
M=9059.320649; G=1555848.307
q0=.00636667654; B0=.8858733264
gd0=124.524926
g0=106.75
a0=.003771204
pref=a0*2891.2/10536.7
pl=1.10e12*2891.2/10536.7
Ts=np.geomspace(500,8e5,200)
gspl=CubicSpline(np.log(Ts),np.array([gstar(t) for t in Ts]))
def row(k,*x):print(k,*['%.8g'%y for y in x])
def pivot(s):
    t=s-.0874414
    if np.min(t)<x[0] or np.max(t)>x[-1]:raise ValueError('outside spectrum')
    return 33.0203971-s,np.exp(P(t)),1+P(t,1),P(t,2)
# soft energy fraction h, energy-weighted inverse momentum ip.
def project(shift,v,h,ip,T,g,gs,eq,d,mag=0):
    ge=gs+eq*((gs+1)*d/(d+1)-gs)
    s=log(2)/12+shift+np.log(v)/4-np.log(g/g0)/4+np.log(ge/g0)/3
    dn=(43/7)*(10.75/ge)**(4/3)*(g/10.75)*(h+mag)/v+eq*4/7*(10.75/d)**(4/3)
    om=pref*(.75*(g/ge)*T*h*ip/v+eq*.2776566/d)
    B=3.24e-6*np.sqrt((mag/v)*(g/2)*(3.90909/ge)**(4/3))
    invk=1.97327e-16/(M/2)*T*1e9/2.34865e-4*(ge/3.90909)**(1/3)
    b1=B*(1+(3.08568e22/invk)**2)**(-1.25)
    return dn,om,s,B,b1,*pivot(s)
def logDM(om):
    # Omega_other is uniform on [0,.24]. Sigma=.0012. Common constants cancel.
    def one(w):
        a=log_ndtr((.12-w)/.0012)
        b=log_ndtr((-.12-w)/.0012)
        return a+np.log(-np.expm1(b-a))
    return np.logaddexp(one(om),one(om+.12*.001508))-log(2)
def likelihood(r,omL=0,mix=False):
    dn,om,s,B,b1,N,A,n,run=r
    tilt=-.5*((n-.9641)/.0044)**2-.5*((run+.0045)/.0067)**2
    amp=-.5*((np.log(10*A)-3.047)/.015)**2
    bmag=-.5*((B if mix else b1)/2.2e-9)**2
    ldm=logDM(om+omL)
    nu=-.5*(dn/.113)**2
    total=nu+tilt+bmag+ldm
    return [nu,ldm,tilt,bmag,total,total+amp]
def sudden(f,q,br,tau,mag,k=.5,eq=1,fixed=False):
    a=((1-f)/2/q**2)**(1/3)
    for i in range(8):a=(.5*(f+(1-f)*a)/q**2)**.25
    D=f+(1-f)*a
    assert np.max(abs(D/(2*q*q*a**4)-1))<1e-6
    h=(f+br*(1-f)*a)/D*np.exp(-tau)
    ip=(f*a+(1-f)*a*br)/(f+(1-f)*a*br)/(M*k)
    shift=np.log(D)/4
    g=140.
    for _ in range(10):
        T=G*(30*q*q*(1-h-mag)/((g+eq)*pi*pi))**.25
        if fixed:g,gs=106.75,106.75
        else:g,gs=np.moveaxis(gspl(np.log(T)),-1,0)
    v=(1-h-mag)*g/(g+eq)
    assert np.max(abs((pi*pi/30)*g*(T/G)**4/(q*q*v)-1))<1e-8
    return (a,shift,v,T,g,gs,*project(shift,v,h,ip,T,g,gs,eq,np.minimum(gd0,gs),mag))
def sample(lo,hi,n,k=.5,fixed=False,mix=False):
    xq,w=leggauss(n)
    tau=0*xq if lo==0 else lo*(hi/lo)**((xq+1)/2)
    L=[];W=[]
    for f in (.59674,.60133):
        for br in B0+np.array([-.02,.02]):
            for mag in [0.,1e-8]:
                result=sudden(f,q0*2**xq[:,None],br,tau[None,:],mag,k,int(lo>0),fixed)
                lp=np.stack(likelihood(result[6:],mix=mix))
                L.append(lp.reshape(6,-1))
                W.append(np.log(np.outer(w,w)/32).ravel())
    weights=np.concatenate(W)
    assert abs(logsumexp(weights))<1e-10
    return logsumexp(np.hstack(L)+weights,axis=1)
if __name__=='__main__':
    print('tau a shift v T g gs dn om s B B1Mpc N As1e9 tilt running')
    for t in [0,.1,1,2.5,4,30]:row('sudden',t,*sudden(.60133,q0,B0,t,1e-8,eq=int(t>0)))
    print('log10 BF extensive over partial, then over free. columns BBN DM tiltRunning B1Mpc joint jointPlusPower')
    for n,kwargs in [(48,{}),(96,{}),(96,dict(k=.25)),(96,dict(k=1.)),(96,dict(fixed=True)),(96,dict(mix=True))]:
        hot=sample(3,100,n,**kwargs)
        partial=sample(.1,4,n,**kwargs)
        free=sample(0,0,n,**kwargs)
        if n==48:coarse=hot-partial
        if n==96 and not kwargs:assert max(abs(coarse-(hot-partial)))<.001
        row(str(n)+' '+str(kwargs)+' partial',*((hot-partial)/log(10)))
        row(str(n)+' '+str(kwargs)+' free',*((hot-free)/log(10)))
