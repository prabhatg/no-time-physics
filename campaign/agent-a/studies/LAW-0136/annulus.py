"""Unreduced spin structures vs theta curvature. Then quadrature vs winding sum."""
import csv, math
import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import k0

mp.mp.dps=70
for t in map(mp.mpf,['0.5','1','2']):
    def th(i,z=0,d=0):
        return mp.jtheta(i,mp.pi*z,mp.exp(-mp.pi*t),d)*mp.pi**d
    C=th(4,0,2)/(4*th(4))-th(1,0,3)/(12*th(1,0,1))
    R=t*t*C/mp.pi**2-1/mp.mpf(6)
    l=sum(4*j/mp.expm1(2*mp.pi*j/t) for j in range(1,55,2))
    assert abs(R-l)<mp.mpf('1e-60')
    for a,b in [(1,1),(1,2),(3,-1)]:
        eps=mp.mpf('1e-9')
        x,y=[1j*t*mp.atan(eps*j)/mp.pi for j in (a,b)]
        spin=th(2)**2*th(3,x)*th(3,y)-th(3)**2*th(2,x)*th(2,y)
        kernel=eps**2*a*b*spin/(th(4)**2*th(1,x)*th(1,y))
        observed=(kernel-eps**2*(a*a+b*b)/2)/eps**4
        expected=-(R+mp.mpf('.5'))*(a*a-b*b)**2/2
        err=abs(observed-expected)/max(1,abs(expected))
        print('tau, fields, quartic, error',t,a,b,mp.nstr(observed,15),mp.nstr(err,5))
        assert err<mp.mpf('1e-8')

def kernel(t):
    # Jacobi product derivatives in open channel for t>=1.
    if t>=1:
        e=math.exp(-math.pi*t)
        c=1/12+sum(2*e**(2*j-1)/(1-e**(2*j-1))**2-
                   2*e**(2*j)/(1-e**(2*j))**2 for j in range(1,11))
        return 12*t*t*c-2
    # Closed channel theta constants. Expand (1+u)^4+(1+v)^4-2 stably.
    w=math.exp(-math.pi/t)
    ev=2*sum(w**(j*j) for j in (2,4,6))
    od=2*sum(w**(j*j) for j in (1,3,5))
    return 2*(ev*(4+ev*(6+ev*(4+ev)))+6*(1+ev)**2*od**2+od**4)

def integral(r):
    # integrate against dimensionless x=r*t, split at t=1
    fn=lambda x:r*r*math.exp(-x)*kernel(x/r)/x
    parts=[quad(fn,a,b,epsabs=1e-13,epsrel=1e-13) for a,b in [(0,r),(r,np.inf)]]
    return np.sum(parts,axis=0)

def winding(r,nmax):
    # l=n*j with j odd. Sum the odd divisors.
    coeff=np.zeros(nmax+1,dtype=np.int64)
    for j in range(1,nmax+1,2):
        coeff[j::j]+=j
    return 96*r*r*sum(coeff[1:]*k0(2*np.sqrt(2*np.pi*r*np.arange(1,nmax+1))))

with open('threshold.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['r','quadrature','quad_error_estimate','Bessel','relative_difference','tail_change'])
    for r in (.01,.1,1.,4.):
        y,e=integral(r)
        n=math.ceil(60**2/(8*math.pi*r))
        u,v=winding(r,n),winding(r,2*n)
        line=[r,y,e,v,abs(v/y-1),abs(u-v)]
        assert y>0 and abs(v/y-1)<1e-8 and abs(u-v)<1e-10*y
        print('ratio',*line)
        out.writerow(['%.13g'%x for x in line])
