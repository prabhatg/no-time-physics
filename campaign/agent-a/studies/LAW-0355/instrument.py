"""Conditioned order marks, exchange curl and a compensated interferometer."""
from math import exp,log,sqrt,pi,erf,sin
from scipy.special import erfcx
from scipy.integrate import quad
import numpy as np

def I(f):
    return quad(lambda r:f(r)*(4*pi*r*r-6*pi*r**3+8*r**4-r**5),0,1)[0]
p=1-I(lambda r:(1-r)**2)
dp=I(lambda r:-8*r*(1-r))
Gamma=log(47/45)
q=exp(-1)/2
# a=e-t=h/3. First two conditional moments of a given n=2
mu=Gamma*dp/3
b=np.array([(Gamma/3)**2*dp**2/p,(Gamma/3)**2*I(lambda r:(8*r*(1-r))**2)])
v=q*b-(q*mu)**2
assert 0<v[0]<v[1]
fmt=lambda *args:' '.join('%.10g'%x for x in args)
print('p dp Gamma mean_a',fmt(p,dp,Gamma,q*mu))
print('score and time-integrated variances',fmt(*v))
print('N fixed-total contrast variance relative to Poisson')
for n in (1024,6**4,8**4,10**4,12**4,16**4):
    q1=(n-1)/(2*n)*(1-1/n)**(n-2)
    q2=(n-1)*(n-2)*(n-3)/(4*n**3)*(1-2/n)**(n-4)
    print(n,fmt(*((q1*b-q2*mu**2)/v)))
# Real Fourier symbols with common i removed. Metric signature +---.
eta=np.diag([1.,-1.,-1.,-1.])
for p0 in (0.,1.,2.):
    for k in (0.,1.,3.):
        d=np.array([p0,k,0.,0.])
        T=np.diag([5.,-2.,-2.,-2.])
        Q=d@eta@T
        assert d[1]*Q[0]-d[0]*Q[1]==3*p0*k
        S=(eta*(d@eta@d)-np.outer(d,d))*3
        U=S-T
        assert np.max(abs(d@eta@S))==0 and np.max(abs(d@eta@U+Q))==0
print('9 divergence, curl and compensator checks passed')
# Variance of unit white driving of a conservative sound mode, wavevector 1.
cs=1/sqrt(3)
for x in (1.,10.,100.):
    y=(x/2-sin(2*cs*x)/(4*cs))/cs**2
    assert abs(quad(lambda u:(sin(cs*u)/cs)**2,0,x,epsabs=1e-11)[0]-y)<1e-9
    print('acoustic elapsed, variance',fmt(x,y))
# Closed branch. Spatial integral of the squared trace via angular average 4/15
rad=quad(lambda u:4*pi*(4/15)*u**6*exp(-u*u)/(2*pi)**3,0,12)[0]
assert abs(rad*8*pi**1.5-1)<1e-12
c=299792458.;G=6.67430e-11
M=1e-14;d=1e-6;R=1e-5
print('tau_s D_score D_timeIntegrated D_score_filtered ratio')
for tau in (.01,.1,1.):
    z=tau/.1
    ratio=sqrt(pi)*z*erfcx(z)
    assert abs(quad(lambda u:exp(-u*u)/(1+(u/z)**2),-12,12)[0]/sqrt(pi)-ratio)<1e-11
    D=(pi/4)*v*(G*M*d*d/c**2)**2*c*tau/R**7
    print(fmt(tau,*D,D[0]*ratio,ratio))
# Random translation of unit spacetime mesh, independent block amplitudes.
n,w=np.polynomial.hermite.hermgauss(40);w/=sqrt(pi)
def m(j,r):
    return sum(w*n**j*np.sinc(n*r/(2*pi))**2)
def factor(ell):
    x=ell/R
    return 2*(m(4,x)*m(0,x)-m(2,x)**2)*m(0,x)*m(0,ell/(c*.1))
assert abs(factor(0.)-1)<1e-12
print('cell_m translated cell variance factor, instantaneous')
for ell in (1e-9,1e-6,1e-5):
    print(fmt(ell,factor(ell)))
