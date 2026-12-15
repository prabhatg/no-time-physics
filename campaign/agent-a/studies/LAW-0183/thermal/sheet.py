"""One loop in the planar matter, resummed electrostatic kernel, bulk Maxwell gas."""
from math import pi,log,sqrt,sinh,cosh,tanh,tan,exp,expm1,log1p
from functools import lru_cache
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import expit, zeta
import numpy as np
K=54.93/(4*pi)
P=pi*pi/15
@lru_cache(None)
def mesh(N):
    x,w=np.polynomial.legendre.leggauss(N)
    return (1-x*x)*.25,w*.5
def pol(q,T,v,m,N=64):
    u,w=mesh(N)
    z=np.sqrt((m*m+(v*q)**2*u).astype(complex))/(2*T)
    h=m/(2*T)
    if m:
        y=np.log(2*np.cosh(z))-h*h*np.divide(np.tanh(z),z,out=np.ones_like(z),where=z!=0)
    else:y=np.log(2*np.cosh(z))
    assert abs(y.imag).max()<1e-11
    return 2*T/(pi*v*v)*(y.real@w)
def thermo(T,v,m):
    a=m/T
    J=log1p(exp(-a))+a*expit(-a)
    I=quad(lambda x:x*x*expit(-x),a,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
    return (2*T/(pi*v*v)*J,2*T**3/(pi*v*v)*I)
def bands(q,T,v,m,N):
    # Independent spectral sum, radial k in energy units of T. Stable overlap and divided difference.
    Q=q*v/T; a=m/T
    c=(2*np.arange(N)+1)*pi/N
    x=np.cos(c); y=np.sin(c)
    def f(k):
        E=np.hypot(a,k)
        F=np.hypot(np.hypot(a,k+Q*x),Q*y)
        D=.5*((k/E-(k+Q*x)/F)**2+(Q*y/F)**2+(a/E-a/F)**2)
        u=expit(-E); w=expit(-F)
        same=np.divide(u-w,F-E,out=np.full_like(w,u*(1-u)),where=abs(F-E)>1e-8)
        return float(k*np.mean(2*((2-D)*same+D*(1-u-w)/(E+F))))
    return T/(2*pi*v*v)*sum(quad(f,b,c,epsabs=1e-10,epsrel=1e-10)[0] for b,c in [(0,Q),(Q,np.inf)])
def propagator(q,H,T,v,m):
    p=pol(q,T,v,m)
    a=tanh(q*H/2)
    return 1/sqrt((2*K*q*a+p)*(2*K*q/a+p))
def interaction(H,T,v,m,N=64):
    # Difference per area per layer scaled by T/H², normalizing to the isolated layered gas.
    def integrand(y):
        u=H*pol(y/H,T,v,m,N)/(2*K*y)
        r=(1-u)/(1+u)
        z=exp(-2*y)
        return y*log((1+r*z+sqrt((1+r*z)**2-4*z/(1+u)**2))/2)
    return quad(integrand,0,24,epsabs=1e-12,epsrel=1e-10,limit=200)[0]/(4*pi)
def run():
    print('K %.10f photon/T^4 %.10f bound %.10f'%(K,P,-zeta(3)/(16*pi)))
    for m in [0,.1]:
        for v in [.8,1]:
            T=1/16
            for q in [1/32,1/8]:
                p=pol(q,T,v,m)
                err=[abs(bands(q,T,v,m,n)/p-1) for n in [128,256]]
                print('Kubo',m,v,q,'%.9f'%p,'relative error below 2e-6 at both grids',max(err)<2e-6)
                assert max(err)<2e-6
    print('beta v m H chi/sheet u_s/T^3 heatPhotonRatio I2/J qsheet kstack khom relPct homogeneous G00(0) Gsame(.125) DeltaF*H²/T')
    maxerr=0
    for beta in [8,16,32,64]:
        T=1/beta
        for v in [.8,1]:
            for m in [0,.1]:
                chi,e=thermo(T,v,m)
                assert abs(pol(0,T,v,m)/chi-1)<1e-11
                if m==0:
                    assert abs(chi/T-2*log(2)/(pi*v*v))<1e-11
                    assert abs(e/T**3-3*zeta(3)/(pi*v*v))<1e-11
                for H in [8,32]:
                    k0=sqrt(chi/(K*H))
                    def denom(k):return pol(1j*k,T,v,m)-2*K*k*tan(k*H/2)
                    assert 1.1*k0<min(pi/H,2*sqrt(m*m+(pi*T)**2)/v)
                    k=brentq(denom,0,1.1*k0,xtol=1e-15)
                    assert abs(denom(k)/chi)<1e-8
                    r0=1/sqrt(chi*(chi+4*K/H))
                    assert abs(propagator(1.e-8,H,T,v,m)/r0-1)<1e-8
                    q=1/8;p=pol(q,T,v,m)
                    g=propagator(q,H,T,v,m)
                    g2=quad(lambda z:1/(2*K*q*(cosh(q*H)-np.cos(z))/sinh(q*H)+p),0,pi)[0]/pi
                    assert abs(g2/g-1)<1e-10
                    f=interaction(H,T,v,m,N=96)
                    maxerr=max(maxerr,abs(interaction(H,T,v,m,N=64)/f-1))
                    assert -zeta(3)/(16*pi)<f<0
                    print(beta,v,m,H,*('%.9g'%x for x in [chi,e/T**3,e/(P*T**4*H),e/chi/T**2,chi/(2*K),k,k0,100*(k/k0-1),r0,g,f]))
    print('interaction quadrature relative error below 1e-5',maxerr<1e-5)
    assert maxerr<1e-5
    for m in [0,.1]:
        T=1/32;q=1/8
        a,b=[np.array(thermo(T,v,m))/H for H,v in [(8,1),(12.5,.8)]]
        assert np.max(abs(a/b-1))<1e-12
        g,s=[propagator(q,H,T,v,m) for H,v in [(8,1),(12.5,.8)]]
        print('rival m',m,'chi/V matterHeat/V G_8 G_12.5 percent difference',*('%.9g'%x for x in [*a,g,s,100*(s/g-1)]))
if __name__=='__main__':run()
