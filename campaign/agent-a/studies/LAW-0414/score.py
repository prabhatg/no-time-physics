"""Conditional neutron evidence with hadronic slope integrated, separate lattice inputs."""
import numpy as np
from scipy.special import ndtr
from scipy.integrate import quad
from scipy.optimize import brentq
from transfer import mu,sd,coefficients,theta,spectra,lift
from math import log,sqrt,pi,hypot
sg=hypot(1.1,.2)
ca=coefficients(mu)
sources=[(.00148,hypot(.00014,.00031)),(.0050,hypot(.0004,.0008))]
def lr(th,y,w):
    # ratio to exactly zero at y_obs=0
    a=th*1.e13/sg
    b=np.hypot(1,a*w)
    return np.exp(-.5*(a*y/b)**2)/b
def power(th,y,w):
    a=th*1.e13/sg
    b=np.hypot(1,a*w)
    return ndtr((-1.959963985-a*y)/b)+ndtr((-1.959963985+a*y)/b)
def evidence(co,y,w,h):
    def f(x):
        e=np.exp(x)
        return (lr(theta(co,e),y,w)+lr(theta(co,-e),y,w))*e/2
    def integral(z):return quad(f,-70,z,epsabs=1e-23,epsrel=2e-11,limit=180)[0]
    area=integral(log(h))
    e90=np.exp(brentq(lambda z:integral(z)/area-.90,-68,log(h)))
    return h/area,e90
def draws():
    # equal error Gaussian diagnostic with rectangular 5-error truncation
    rng=np.random.default_rng(414)
    z=rng.normal(size=(35000,10))
    z=z[np.max(abs(z),axis=1)<=5][:32768]
    assert len(z)==32768
    x=mu[:10]+sd[:10]*z
    a,b,r=coefficients(x)
    print('charged slope .025 .50 .975',*('%.6g'%v for v in np.quantile((a+b).imag,[.025,.50,.975])))
    return a,b,r
def avg(co,y,w,h,N):
    v,t=np.polynomial.legendre.leggauss(N)
    lo,hi=-55,log(h)
    accum=0
    for x,p in zip(v,t):
        e=np.exp((lo+hi+(hi-lo)*x)/2)
        accum+=p*e*np.mean(lr(theta(co,e),y,w)+lr(theta(co,-e),y,w))
    return h/((hi-lo)*accum/4)
if __name__=='__main__':
    err=hypot(.00017,.00012)
    print('beta A sigma %.9g log10 coherent domain vs reset %.9g'%(err,(.5*(.11985/err)**2+log(sqrt(2*pi)*err/2))/log(10)))
    print('opposite domain admixture for 90%% power fixed magnitude %.7g'%(3.241515*err/(2*.11985)))
    sample=draws()
    for y,w in sources:
        print('coefficient and sd',y,'%.7g'%w)
        print('BF zero vs +1e-6 %.7g'%(1/lr(theta(ca,1e-6),y,w)))
        root=brentq(lambda a:power(theta(ca,a*1e-10),y,w)-.90,0,20)
        print('90%% power positive epsilon %.7g'%(root*1e-10))
        for h in [1e-8,1e-6,1e-4]:
            print('width',h,'BF zero vs free %.8g, 90%% abs %.8g'%evidence(ca,y,w,h))
        old=avg(sample,y,w,1e-6,160)
        new=avg(sample,y,w,1e-6,256)
        assert abs(old/new-1)<1e-5
        print('charged marginal BF zero/free %.6g (resolution check %.6g)'%(new,old))
        U,D=spectra(mu)
        alt=(np.sum(lift(mu)*D/U),np.sum(lift(mu).conj()*U/D),ca[2])
        print('receiver BF zero/free %.7g'%evidence(alt,y,w,1e-6)[0])
        for signs in [[1,-1,-1],[-1,1,-1],[-1,-1,1]]:
            print('signs',signs,'BF zero/free %.6g'%evidence(coefficients(mu,signs),y,w,1e-6)[0])
