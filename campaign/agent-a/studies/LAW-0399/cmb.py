"""Frozen summary likelihood. All log evidence values relative to unit peak factors."""
import numpy as np
from scipy.special import ndtr, roots_legendre
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import brentq
from math import pi
# n_s, sigma_n, ln(10^10 As), sigma_a. Table 5 of ACT DR6 and Planck VI.
samples={'P-ACT':(.9709,.0038,3.056,.013),
         'Planck18':(.9649,.0042,3.044,.014),
         'ACT':(.9666,.0077,3.053,.013),
         'P-ACT-LB':(.9743,.0034,3.060,.0115),
         'P-ACT-LB2':(.9752,.0030,3.062,.011)}
rb,lb=np.loadtxt('bk18.txt').T
assert len(rb)==100 and np.min(np.diff(rb))>0
def bk(r,mode='table'):
    assert r.min()>=0 and r.max()<=rb.max()
    if mode=='table':return np.interp(r,rb,lb)
    return np.exp(-.5*(r*1.959964/.036)**2)

def slow(N,y=0.):
    # alpha=-xi_g>0, y=1/alpha. y=0 gives the independent plateau.
    u=6+y
    xe=16/(y+np.sqrt(y*y+32*u))
    x=8*N/u+xe+4
    for _ in range(7):
        v=u*(x-xe)-6*np.log((1+x)/(1+xe))-8*N
        x-=v/(u-6/(1+x))
    assert np.max(abs(v))<1e-10
    B=y+u*x
    eps=8/(x*B)
    ns=1-2*eps-8*(1+x)*(y+2*u*x)/(x*B**2)
    # A_s = lambda / alpha^2 times A
    A=(x/(1+x))**2/(96*pi*pi*eps)
    return ns,16*eps,A

def quad(n,a,b):
    z,w=roots_legendre(n)
    return a+(z+1)*(b-a)/2,w*(b-a)/2

def score(data,n=96,mode='table',high=60,lam=.01,rho=0.,lo=.01,hi=1e6):
    sn,dn,sa,da=data
    a,w=quad(n,50,high)
    w/=(high-50)
    ns,r,_=slow(a)
    def kernel(t,v,x):
        d=(t-sn)/dn
        if x is None:
            shift=sa+rho*da*d
            q=da*np.sqrt(1-rho*rho)
            level=(ndtr((4-shift)/q)-ndtr((2-shift)/q))*np.sqrt(2*pi)*q/2
        else:level=np.exp(-.5*(((x-sa)/da-rho*d)**2)/(1-rho*rho))
        return np.exp(-.5*d*d)*level*bk(v,mode)
    base=w@kernel(ns,r,None)
    # local quadrature near A_s peak with both far tails retained
    guess=np.log(np.sqrt(1e10*lam*slow(a)[2]/np.exp(sa)))
    z=0.;av=0.;sq=0.
    for left,right in [(np.log(100),guess-.12),(guess-.12,guess+.12),(guess+.12,np.log(hi))]:
        q,W=quad(n,np.array(left).reshape(-1,1),np.array(right).reshape(-1,1))
        assert np.min(W)>0
        alpha=np.exp(q)
        t,v,A=slow(a[:,None],1/alpha)
        ll=kernel(t,v,np.log(1e10*A*lam/alpha**2))
        wc=w[:,None]*W*ll
        z+=wc.sum()
        av+=(wc*alpha).sum()
        sq+=(wc*alpha**2).sum()
    cond=z/np.log(hi/100)
    free=z/(2*np.log(hi/lo))
    # fixed spectator vs a free competitor with 1/2 plateau, 1/2 Higgs
    return np.array([np.log(base),np.log(cond),np.log(free),base/cond,base/free,
                     2*base/(base+free),2*base/(base+cond),av/z,np.sqrt(sq/z-(av/z)**2)])

def show(tag,data,**opts):
    x=score(data,96,**opts)
    zz=score(data,160,**opts)
    assert np.max(abs(x-zz)/(1+abs(zz)))<2e-6
    print(tag,*('%.6f'%a for a in zz))

print('BK18 maximum location, tabulated-range flat r 95pct')
cdf=cumulative_trapezoid(lb,rb,initial=0)
print('%.7f %.7f'%(rb[np.argmax(lb)],np.interp(.95*cdf[-1],cdf,rb)))
print('N plateau ns r BK, Higgs alpha at P-ACT amplitude, ns r')
for N in (50,55,60,65):
    s,r,A=slow(N)
    f=lambda x:np.log(1e10*.01*slow(N,1/x)[2]/x**2)-samples['P-ACT'][2]
    al=brentq(f,100,1e6)
    t,v,_=slow(N,1/al)
    print(N,*('%.8f'%x for x in [s,r,bk(r),al,t,v]))
print('sample n pull at N55 and N60, N matching central tilt')
for tag,(m,d,*_) in samples.items():
    print(tag,'%.5f %.5f %.3f'%((slow(55)[0]-m)/d,(slow(60)[0]-m)/d,brentq(lambda N:slow(N)[0]-m,20,150)))
print('sample lnZ_plateau lnZ_Heligible lnZ_Hjoint B_P/Heligible B_P/Hjoint B_P/mix_joint B_P/mix_eligible alpha_mean sd')
for tag,data in samples.items():show(tag,data)
d=samples['P-ACT']
for tag,opts in [('limit',dict(mode='limit')),('wideN',dict(high=70)),('lambda.1',dict(lam=.1)),
                 ('corr+.5',dict(rho=.5)),('corr-.5',dict(rho=-.5)),('prior1-1e5',dict(lo=1,hi=1e5))]:
    show(tag,d,**opts)
show('LB2wide',samples['P-ACT-LB2'],high=70)
print('spectator fixed/free 1 exactly')
