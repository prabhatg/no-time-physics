"""One-sided local Coulomb spectral model in M=1 units."""
import csv
from math import pi, sqrt, log, asinh, ceil
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq

def setup(n,l):
    j=np.arange(1.,n+1)
    y,w=roots_legendre(l)
    def run(alpha,t,cut,poles,c):
        b=alpha**2/4
        zmax=min(1/alpha if cut else np.inf,10/sqrt(t*b))
        z=(y+1)*zmax/2
        measure=w*zmax/2*z/(-np.expm1(-2*pi/z))
        mu=2+b*z*z
        if poles:
            mu=np.r_[2-b/j**2,mu]
            measure=np.r_[j**-3,measure]
        def obs(p):
            e=np.hypot(mu,p*c)
            W=measure*np.exp(-t*(e-e.min()))/e
            W/=W.sum()
            mean=W@e
            slope2=mean**2*(W@(1/e**2))+t*mean*(mean*(W@(1/e))-1)
            return mean,W[0] if poles else 0,c*sqrt(slope2)
        r,f,v=obs(0)
        u,g,_=obs(.5)
        a,h,_=obs(1.)
        return np.array([f,g,h,r,v,2*sqrt(u**2-r**2),sqrt(a**2-r**2)])
    return run

low=setup(2048,100)
high=setup(8192,180)
error=np.zeros(7)
with open("slopes.csv","w") as fd:
    emit=csv.writer(fd,lineterminator='\n')
    emit.writerow("alpha Mt Bt halfcut poles c f0 f05 f1 Eeff0 v0 v05 v1".split())
    for al in (1/32,1/16,1/8):
        b=al**2/4
        calls=[16,32,64,128]+[x/b for x in (.25,1,2,4,8)]
        for t in calls:
            for cut in (0,1):
                for poles in (0,1):
                    for c in (1,1.02):
                        args=(al,t,cut,poles,c)
                        x=high(*args)
                        error=np.maximum(error,abs(x-low(*args))/np.maximum(x,1e-20))
                        emit.writerow([al,t,t*b,cut,poles,c,*('%.11g'%u for u in x)])
                        assert np.all(x[4:]>c-1.e-8)
                        if c==1 and not cut:
                            print('%g %g %g %d'%(al,t,t*b,poles),*('%.9g'%u for u in x))
        t=brentq(lambda t:high(al,t,0,1,1)[0]-.99,1/b,10/b)
        p=brentq(lambda t:high(al,t,0,1,1)[2]-.99,1/b,10/b)
        print('99pct Mt0 Mt1 Bt0 Bt1 rest decades deep/shallow %.8g %.8g %.8g %.8g %.8g %.8g'%(
            t,p,t*b,p*b,(2-b)*t/log(10),(2-1.495584875)/b))
        for goal in (0.,.99):
            tgap=brentq(lambda t:high(al,t,0,1,1)[3]-(2-goal*b),.05/b,10/b)
            print("gap fraction",goal,"Bt %.9g 1s fraction %.9g"%(b*tgap,high(al,tgap,0,1,1)[0]))
        for m in (.1,.05,.025,.0125):
            M=2*asinh(m)
            print('m',m,'period lower bound',2*ceil(p/M))
print('max relative refinements',*('%.5g'%e for e in error))
assert max(error)<1e-5
