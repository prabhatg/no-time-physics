from math import pi, exp, sqrt, erfc, cos, sin, cosh, sinh
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
K = 54.93/(4*pi)
L = sqrt(4*pi)
bulk = -2*L**2/(3*(4*pi)**2)
def coefficients(y):
    I = 2*(L*exp(-y/L**2)-sqrt(pi*y)*erfc(sqrt(y)/L))
    J = 2/3*(L**3*exp(-y/L**2)-y*I)
    return I/(3*L**3), 2*J/L**3
print('K, minimal vector B, bare-free vector vacuum','%.10g %.10g %.10g'%(K,bulk,-.5))
for m in [0,.1]:
    D,V = coefficients(m*m)
    # s=u^-2
    for n,goal in [(0,D*3*L**3),(2,V*L**3/2)]:
        assert abs(quad(lambda u:2*u**n*exp(-m*m/(u*u)),0,L,epsabs=1e-12,epsrel=1e-12)[0]-goal)<1e-10
    if m:
        h=1e-6
        assert abs((coefficients(.01+h)[1]-coefficients(.01-h)[1])/(2*h)+6*D)<1e-8
    print('m D V deltaV','%.1f %.10g %.10g %.10g'%(m,D,V,V-coefficients(0)[1]))
    print('B H v  c_parallel c_normal   B needed c_normal>=.99')
    for B in [-bulk,1.]:
        for H in (8,32):
            for v in (1.,.8):
                cp=sqrt((B+D/H)/(B+D/H/v**2))
                cz=sqrt(B/(B+D/H/v**2))
                print('%.7g %d %.1f %.8f %.8f %.8f'%(B,H,v,cp,cz,.99**2*D/(H*v**2*(1-.99**2))))
                p=.003/H
                for tangential,c in [(True,cp),(False,cz)]:
                    k,l=(p,0.) if tangential else (0.,p)
                    def residual(w):
                        u=(w*w-k*k)*H*H
                        z=sqrt(abs(u))
                        if z==0: C,S=1.,1.
                        elif u>0:C,S=cos(z),sin(z)/z
                        else:C,S=cosh(z),sinh(z)/z
                        return C+D*H*(k*k-w*w/v**2)*S/(2*B)-cos(l*H)
                    speed=brentq(residual,.1*p,1.1*p,xtol=1e-16)/p
                    assert abs(speed-c)<1e-7
def nodes(n,top):
    u,f=leggauss(n)
    return (u+1)*top/2,f*top/2
def pi0(q,m,n):
    if not m:return q/8
    u,w=nodes(n,1)
    f=u*(1-u)
    return q*q/pi*sum(a*b/np.sqrt(m*m+q*q*a) for a,b in zip(f,w))
def energy(m,v,H,n):
    # t = q H. Even polar angles, both channels.
    t,w=nodes(n,25.)
    mu,b=nodes(30,1.)
    q=t[:,None]/H
    res=np.zeros(4)
    f2=v*v+(1-v*v)*mu[None,:]**2
    P=pi0(q*np.sqrt(f2),m,n)
    u=np.exp(-2*t[:,None])
    amp=w[:,None]*b[None,:]*q*q/(4*pi*pi*H)
    for z in [P,P/f2]:
        r=z/(z+2*K*q)
        a=1-2*r
        root=np.sqrt((1-u)*(1-a*a*u))
        Y=2*r*r*u/(1-a*u+root)
        for j,y,yp in [(0,r*r*u,r*r),(2,Y,(r*r+a*Y)/root)]:
            res[j]+=np.sum(amp*np.log1p(-y))
            res[j+1]-=np.sum(amp*(2*q*u*yp/(1-y)))
    return res
def normal():
    # Direct Brillouin-zone average of log normalized layer symbol
    k=(np.arange(8192)+.5)*2*pi/8192
    for t in [.02,.2,2.,5.]:
        for r in [.0001,.012,.08]:
            u=exp(-t)
            a=1-2*r
            Z=1-r+r*(1-u*u)/(1+u*u-2*u*np.cos(k))
            y=2*r*r*u*u/(1-a*u*u+sqrt((1-u*u)*(1-a*a*u*u)))
            assert abs(np.log(Z).mean()-np.log1p(-y))<1.e-13
normal()
print('m v H     pair E,P      stack E,P per period         stack/pair pressure')
for m in [0.,.1]:
    for v in [.8,1.]:
        for H in [8,32]:
            x=energy(m,v,H,144)
            y=energy(m,v,H,96)
            assert np.max(abs(y/x-1))<1.e-5
            assert (x<0).all() and x[2]<x[0] and x[3]<x[1]
            h=H*1.e-4
            z=(energy(m,v,H-h,96)-energy(m,v,H+h,96))/(2*h)
            assert np.max(abs(z[::2]/x[1::2]-1))<1.e-5
            if not m:
                assert np.max(abs(3*x[::2]/(H*x[1::2])-1))<1.e-5
                if v==1:
                    r=1/(16*K+1)
                    analytic=-sum(r**(2*j)/j**4 for j in range(1,10))/(8*pi*pi*H**3)
                    assert abs(x[0]/analytic-1)<1e-9
            print(m,v,H,*('%.9g'%a for a in x),'%.7f'%(x[3]/x[1]))
print('Passed proper-time coefficients, derivative, Bloch speeds, periodic average, quadrature, pressures and massless checks')
