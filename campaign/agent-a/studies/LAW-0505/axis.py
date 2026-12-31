"""Distinguish a coordinate relabeling from physically selecting an axis."""
from response import kernel,m0
from scipy.special import i0e,i1e,roots_legendre
import numpy as np
from math import log,sqrt

def coef(a,m):
    b=np.linspace(-52,log(64/m**2),101)
    t,w=roots_legendre(28)
    u=np.exp((b[1:]+b[:-1])[:,None]/2+np.diff(b)[:,None]*t/2)
    r=u/2; F=i0e(r); C=i1e(r)/F
    G=i0e(r*a*a); T=i1e(r*a*a)/G
    W=w*np.diff(b)[:,None]/2*(u*F*F)*(u*F*G)*np.exp(-u*m*m)
    P=(1+C)/2; H=(3-C)/24
    B=np.sum(W*(P/4+H*C))
    E=np.sum(W*(P/4+H*T))
    rcp=np.where(r<2000,r*(1-C*C)-C,(.5+.25/r+.375/r**2+25/(32*r**3))/r)
    return B,E,np.sum(W*H*rcp)/B
def direct(a,m):
    h,w=roots_legendre(68)
    x=np.sin(np.pi*(h+1)**2/8)**2
    w=w*(h+1)/2
    X=x[:,None,None];Y=x[None,:,None];T=x[None,None,:]
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]*(1-Y)
    B=E=0
    for v,l in zip(x,w):
        R=m*m+X+Y+T*a*a+v
        g=(2*Y-R)/R**4
        for j,z in [(X,1),(T,a*a)]:
            val=np.sum(W*(.25/R**2-g*(R*(1-2*j)/2-z*j*(1-j))))*l
            if z==1:B+=val
            else:E+=val
    return B,E
def speed(a,m):
    b,e,_=coef(a,m)
    return sqrt(b/e)
for m in [.3,.1,m0]:
    b,e,d=coef(1,m)
    assert abs(kernel(m,32)[0]-b)<1e-10 and b==e
    eps=1e-5
    slope=(speed(1-eps,m)-speed(1+eps,m))/(2*eps)
    assert abs(d-slope)<1e-8
    print('m %.9g slope %.10g finite %.9g LEP log-a budget %.8g'%(m,d,slope,1.2e-11/d))
    for a in [.5,1,2,10,1000,1e6]:
        b,e,_=coef(a,m)
        print("a %g aB %.10g E/a %.10g relative speed %.10g"%(a,b*a,e*a,sqrt(b/e)))
        assert a==1 or (a-1)*(e-b)>0
        if m==.3 and a in [.5,2]:
            x=direct(a,m)
            print('direct B E/a^2 %.10g %.10g'%x)
            assert np.max(abs(np.subtract(x,[b,e])))<1e-5
    assert abs(sqrt(b/e)-{.3:.8710147397,.1:.9133883875,m0:.9951665795}[m])<1e-8
