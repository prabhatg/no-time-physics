"""Conditional forward likelihood. Rates k in GeV^3, T in K, radii pc."""
from math import pi,exp,sqrt,log
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
m,hbar,erg=.938272,6.582119569e-25,624.150907446
R,pc,sun,mp=350,3.085677581e18,1.98847e33,1.67262e-24
neutral=2.8e5*sun/(mp*4*pi/3*(R*pc)**3)
n=neutral+.0012
literal=m*hbar*7e-30/(3*n)
phys=literal*erg
def profile():
    # Reconstruct the isothermal core from Kim's halo and measured WNM mass.
    rs=709
    rho=3.8*1.78266192e-24*pc**3/sun
    def delta(r):
        x=r/rs
        return 4*pi*.00430091*rho*rs**2*quad(lambda u:(u-u*u/x)/((1+u)*(1+u*u)),0,x)[0] if x else 0.
    r=np.arange(0,351,25)
    g=np.array([-delta(x)/6.9**2 for x in r])
    g[0]=g[1]
    def mean(fun):
        return quad(lambda x:3*x*x/R**3*fun(x),0,R,points=r)[0]
    norm=neutral/mean(lambda x:exp(np.interp(x,r,g)))
    def a(x):return norm*exp(np.interp(x,r,g))
    assert abs(mean(a)+.0012-n)<1e-12
    n2=mean(lambda x:(a(x)+.0012)**2)
    print('pc nHI nH T(K) relative local heat/cool at global equality')
    for x in r:print(x,'%.6f %.6f 6100 %.4f'%(a(x),a(x)+.0012,n2/(n*(a(x)+.0012))))
    print('mean H, mean H^2, Eq2 rough, Ly-alpha 7552, tcool Gyr',
        '%.8g %.8g %.6g %.6g %.6g'%(n,n2,n2*10**(-27.6-1.74)*6000**.6,
        7.5e-19*exp(-118348/7552)/(1+sqrt(.07552))*neutral*.0012,
        1.5*n*1.380649e-16*6000/7e-30/3.15576e16))
X=lambda T:exp(118348*(1/7552-1/T)) if T>0 else 0.
b=(14.6/7-(7552/6000)**.6)/(1-(7552/6000)**.6*X(6000))
a=1-b*X(6000)
def heat(T,metal=False):return (T/6000)**.6 if metal else a*(T/6000)**.6+b*X(T)
def temperature(H,metal):
    if metal:return 6000*H**(5/3)
    return brentq(lambda t:heat(t)-H,0,1e6)
def L(H,vs,metal):
    T=temperature(H,metal)
    return sum(exp(-.5*((sqrt(v*v+7.1**2*T/6100)-7.1)/.4)**2) for v in vs)/len(vs)
def cap(v=0,k0=phys,metal=False):
    T=6100*((7.1+1.644854*.4)**2-v*v)/7.1**2
    return k0*heat(T,metal)
def score(label,k0=phys,upper=1.e-51,f=1.,vs=(0,2,4),h=2.,metal=False):
    # convolution of two uniform heating powers
    K=f*upper/k0
    def integ(t,limit=1e99):
        end=min(h+t,limit)
        points=[x for x in [t,h,1.,1.5,2.,3.,5.,10.,20.,50.] if 0<x<end]
        def fun(u):
            wt=max(0,min(h,u)-max(0,u-t))/t if t else 1.
            return L(u,vs,metal)*wt/h
        return quad(fun,0,end,points=points,epsabs=1e-12,epsrel=1e-10)[0]
    z0,z1=integ(0),integ(K)
    q=brentq(lambda u:u*integ(K*u)/z1-.95,0,1)
    print('%-19s %.9g %.9g %.9g %.9g %.6f %.6f'%(label,z0,z1,z0/z1,q*upper,integ(K,1)/z1,1-integ(K,heat(7552,metal))/z1))
    return z0/z1
if __name__=='__main__':
    profile()
    print('A B k0 literal, cgs','%.10g %.10g %.10g %.10g'%(a,b,literal,phys))
    print('model Z0 Z1 BF01 posterior95 T<6000 T>7552')
    assert score('literal',literal)>10
    assert .99<score('cgs')<1
    score('widened',upper=erg*1.e-51)
    score('wider',upper=1.e-48)
    score('starved',upper=erg*1e-51,h=.5)
    score('metal',upper=erg*1e-51,metal=True)
    for v in [0,2,4]:score('bulk '+str(v),upper=erg*1e-51,vs=(v,))
    for f in [1,.1,.01,0]:score('retained '+str(f),upper=erg*1e-51,f=f)
    print('f_local coherence net_f ceiling(v=0 2 4)')
    for f in [1,.1,.01,0]:
        for eta in [0,.5,.9,.99]:
            F=f*(1-eta)
            print(f,eta,'%.4f'%F,*['%.6g'%(cap(v)/F) if F else 'unbounded' for v in [0,2,4]])
    for r in [.75,1,1.25]:
        print('density multiplier, fixed anchors, n^2 cooling',r,'%.6g %.6g'%(cap()/r,cap()*r))
    print('metal only, alternate norm, free electron common k, proportional m²',
          *['%.7g'%x for x in [cap(metal=True),cap()*3.8/7,cap()/(1+.0012/n*m/.000511),cap()/(1+.0012/n*.000511/m)]])
    for age in [.1,1,10]:
        print('age Gyr, from cold ceiling',age,'%.6g'%(cap()+m*hbar*8.617333262e-14*6100*((7.1+.4*1.644854)/7.1)**2/(2*age*3.15576e16)))
    # Pratt et al., Table 1. L1, T3, YX with error endpoints.
    y=1/12
    for name,L1,dL,T3,dT,Y,lo,hi in [
        ('J0003.8+0203',1.88,.01,3.87,.10,7.69,.26,.26),
        ('J0006.0-3443',4.13,.05,5.18,.20,22.74,1.21,1.22),
        ('J0020.7-2542',6.52,.04,5.55,.13,22.41,.63,.65)]:
        count=.75*1e13*sun*Y/(mp*T3)
        scale=L1*1e44*erg*m*hbar/(3*count)
        tc=1.5*(2+3*y)*count*T3*1.602176634e-9/(L1*1e44*3.15576e16)
        print(name,'Mgas/Msun tc(Gyr) common-k mass^2 law and error multipliers',
              '%.6g %.4f %.6g %.6g %.5f %.5f'%(1e13*Y/T3,tc,scale/(1+y/4+(1+2*y)*m/.000511),
              scale/(1+4*y+(1+2*y)*.000511/m),(1-dL/L1)*(1-dT/T3)/(1+hi/Y),(1+dL/L1)*(1+dT/T3)/(1-lo/Y)))
