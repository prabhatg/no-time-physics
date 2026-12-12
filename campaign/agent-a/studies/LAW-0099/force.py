import numpy as np
from scipy.integrate import quad
from scipy.special import kve,kv,roots_laguerre
from vacuum import D,L,pi
from math import exp,sqrt,cosh,log10
Mp=2.435e18;m=sqrt(D['eig'][0])*1e12/Mp
range_m=1.973269804e-16/m
a,s,_=np.array(D['axes'])[:,0]*[1,sqrt(2),sqrt(2)]
def electron(t):
    y=.5857094198516904;R=L*exp(s*t)
    return exp(a*t/2)*sqrt(6*R)*sum(exp(-6*pi*R*(y-k)**2) for k in range(-5,6))
def response(q,G):
    e=.5*(electron(q)+electron(-q))/electron(0)
    h=cosh(a*q)
    return np.array([G*(1-h),np.log(cosh(a*q/2)),np.log(e),-np.log(h)])
def sensitivity(A,Z):
    asym=(A-2*Z)/A;em=Z*(Z-1)/A**(4./3)
    return np.array([.093-.036/A**(1/3)-.020*asym**2-.00014*em+.0017*asym,.00055*Z/A,1.e-4*(-1.4+8.2*Z/A+7.7*em)])
Ti=.9*sensitivity(47.9,22)+.06*sensitivity(27,13)+.04*sensitivity(50.9,23)
Pt=.9*sensitivity(195.1,78)+.1*sensitivity(102.9,45)
for G in (25,35,30):
    v=[]
    for q in (.0002,.0001):
        v.append(2*response(q,G)/q**2)
    g,r,e,f=(4*v[1]-v[0])/3
    A,B=[g+Q@[r-g,e-g,f] for Q in (Ti,Pt)]
    print('G, curvatures gluon quark electron alpha Ti Pt, optical vibrational',G,g,r,e,f,A,B,-6.95*f,.5*(e-g))
    print('clock log shifts',-6.95*response(1e-5,G)[3],.5*np.diff(response(1e-5,G)[[0,2]])[0])
print('mass GeV and range m',m,range_m)
for x in (.1,1,10):
    integ=quad(lambda u:exp(-2*x*np.hypot(1,u)),0,np.inf,epsabs=1.e-21,epsrel=1.e-11)[0]
    err=abs(integ/kv(1,2*x)-1)
    print('point mr quadrature relative',x,err)
    assert err<1e-7
def slab(d,n):
    x=d/range_m;T=5.e-6/range_m
    w,W=roots_laguerre(n)
    z=x+w/2
    integral=W@(w*kve(1,2*z)/z)/(4*T*T)
    return log10(abs(A*B)*(m/Mp)**2/(4*pi*pi)*integral)-2*x/np.log(10)
for gap in [1,10,52]:
    print('gap um log10 pressure ratio',gap,*[slab(gap*1e-6,n) for n in (16,64)])
