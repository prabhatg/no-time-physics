"""Leading compact phase response per unrooted staggered field, no gauge action."""
import numpy as np
from scipy.special import i0e,i1e,roots_legendre
from math import pi,log,sqrt
m0=.000510999/1.22089e19

def kernel(m,n):
    # u = Schwinger parameter. F = scaled Bessel I0. r = u/2.
    # integrate in log(u), tails below 1e-27 near zero, exponentially small at infinity
    edges=np.linspace(-32,log(64/m**2),1+int((log(64/m**2)+32)/2))
    t,w=roots_legendre(n)
    z=(edges[1:]+edges[:-1])[:,None]/2+np.diff(edges)[:,None]*t/2
    u=np.exp(z); r=u/2
    F=i0e(r); C=i1e(r)/F
    Cp=1-C/r-C*C
    # w2 = r² C'(r) by asymptotic expansion at large r
    w2=np.where(r<2000,r*r*Cp,.5+.25/r+.375/r**2+25/(32*r**3))
    a=(1-C)/2; p=(1+C)/2
    # avoid cancellation in r*a
    ra=np.where(r<2000,r*a,.25+1/(16*r)+1/(16*r*r)+25/(256*r**3))
    weight=w*np.diff(edges)[:,None]/2*np.exp(-m*m*u)*(u*F*F)**2
    K=ra*C/(3*u)+p*(.25+C/12)
    L=-(ra*C*2/45+a*w2/15)/u+p*(-1/48-29*C/720-w2/(20*r))
    return np.array([(weight*f).sum() for f in [K,L]])

def direct(m,n):
    # Expand unsubstituted finite-q integrand in the original four momenta.
    # Average odd terms by reflection. q=(p,i*p,0,0), polarization on 3.
    a,w=roots_legendre(n)
    x=np.sin(pi*(a+1)**2/8)**2
    w=w*(a+1)/2
    X=x[:,None,None];Z=x[None,:,None];Y=x[None,None,:]
    wt=w[:,None,None]*w[None,:,None]*w[None,None,:]*(1-Y)
    b=X*(1-X);e=Z*(1-Z)
    A=(Z-X)/2; D=-(1-X-Z)/24
    K=L=0.
    for h,s in zip(x,w):
        R=m*m+h+X+Y+Z
        N=2*Y-R
        J=2*R*A-b+e
        K+=s*np.sum(wt*(.25/R**2-N*(R*(1-2*X)/2-b)/R**4))
        L+=s*np.sum(wt*(-1/(24*R**2)+N*((J**2-4*b*e)/R**6-(A**2+2*R*D+(b+e)/3)/R**4)))/2
    return np.array([K,L])

if __name__=='__main__':
    print("gap K L L/K alpha_inverse_per_field")
    for m in (1.,.3,.1,.03,.01,.001,1e-5,1e-10,1e-15,m0):
        k,l=kernel(m,32)
        assert max(abs(kernel(m,20)-[k,l]))<2e-10
        print("%.9g %.10g %.10g %.10g %.10g"%(m,k,l,l/k,4*pi*k))
        if m>=.099:
            for n in [24,40,64]:
                d=direct(m,n)
                print('direct',n,*['%.10g'%v for v in d])
            assert max(abs(d-[k,l]))<1e-5
    b=2/(3*pi*pi)
    print('leading log K %.10g L %.10g finite K %.10g finite L %.10g'%(b,-11*b/60,k+b*log(m),l-11*b*log(m)/60))
    print("measured alpha would require N %.9g"%(137.035999177/(4*pi*k)))
    print("axis phase cubic photon %.9g matter %.9g Maxwell plaquette %.9g"%(l/k,-1/3,-1/12))
    print("N3 alpha_inverse %.10g N3 bare correction %.10g"%(12*pi*k,137.035999177/(4*pi)-3*k))
    print("massive matter low-p speed-squared deficit at m0 %.10g"%(2/3*m0*m0))
