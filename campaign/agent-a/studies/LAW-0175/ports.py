"""First variation of an independent populated port test, an exploratory rival."""
from math import pi,sqrt,log
import numpy as np
D=np.loadtxt('counts.dat')
M=np.loadtxt('maxima.dat')
# State perturbation resulting in one bin's prescribed energy, CFT weight.
def entropy(p):
    return -p*log(p)-(1-p)*log(1-p)
for n in (32768,262144):
    i=D[:,0]==n
    _,u,v,L,U,V=D[i].T
    R=(n*3/(2*pi))**.25
    a=sqrt(3)/10
    m=(3/pi)**.25*__import__('math').gamma(.25)/4
    flat=4*pi*R*R*a
    raw=L/flat
    corr=raw-2*M[i]/(4*pi*R**3*m)
    k=4*pi*R**4/15
    print('N',n,'response per unit v in reference area units')
    def slope(y):
        d=(y[v>0]-y[v<0])/.36
        return '%.7f +/- %.7f'%(d.mean(),d.std(ddof=1)/8)
    print('imposed T from center Einstein value, unit entropy, mixed port')
    for W in (1,54,75):
        m2=W/(24*pi)
        e=-6*m2/R**2
        dp=2*pi*k*e/(log(2)*n)
        assert abs(dp)*.18<1/3
        der=n*(entropy(1/3+dp*.0001)-entropy(1/3-dp*.0001))/.0002
        assert abs(der/(2*pi*k*e)-1)<1.e-6
        print(W,'dp/dv %.10g modular %.8f'%(dp,2*pi*k*e/flat),
              'raw',slope(raw+v*der/flat),'corrected',slope(corr+v*der/flat))
    print('passive whole-port coherent displacement, delta S=0, corrected edge only',slope(corr))
    print('matched area and modular terms, stress from nested counts',slope(corr-.4*V))
