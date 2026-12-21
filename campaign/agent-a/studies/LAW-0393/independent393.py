"""Independent check for LAW-0393. Thermal primitives by adaptive ODE.
All k inside computations in 1e-50 GeV^3, widths in km/s.
"""
from math import pi, sqrt, exp, log
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from scipy.special import ndtri

mp = 1.67262e-24
pc = 3.085677581e18
solar = 1.98847e33
conv = 624.150907446*.938272*6.582119569e-25/3*1e50
nLeo = 2.8e5*solar/mp/(4*pi/3*(350*pc)**3)+.0012
atoms = 4.2e5*solar/mp
obs2 = atoms/(2*pi*1.5e20)
r = sqrt(obs2-(140*pc)**2/(8*log(2)))
effective = atoms/(2*sqrt(pi)*r)**3
print('LGS3 obs,r pc, center, weighted n cm^-3',
      '%.9g %.9g %.9g %.9g'%(sqrt(obs2)/pc,r/pc,effective*sqrt(8),effective))

def lgs(T):
    metal = 10**(-27.6-1.5)*T**.6
    x = sqrt(T/1.e5)
    lya = .01*7.5e-19*exp(-118348/T)/(1+x)
    k, dk = metal+lya, (.6*metal + lya*(118348/T-.5*x/(1+x)))/T
    return tuple(f*effective*conv for f in (k,dk))

def leo(T):
    u = (7552/6000)**.6
    v = exp(118348*(1/7552-1/6000))
    a = (7-14.6*v)/(1-u*v)
    b = (14.6-7*u)/(1-u*v)
    metal, lya = a*(T/6000)**.6,b*exp(118348*(1/7552-1/T))
    return tuple(f*conv*1.e-30/nLeo for f in
                 (metal+lya,(.6*metal+118348*lya/T)/T))

def build(name,fun,vs,obs,err,limit=18000.):
    k0=fun(6000)[0]
    def primitive(T,_):
        jac=fun(T)[1]
        return [jac*exp(-.5*((sqrt(7.1**2*T/6100+v*v)-obs)/err)**2) for v in vs]
    # Omit T below 1e-9 K, whose contribution is below display precision.
    cold=1e-9
    sol=solve_ivp(primitive,(cold,18000.),[0.]*len(vs),method='DOP853',
                  rtol=5e-13,atol=1e-15,dense_output=True,max_step=100)
    assert sol.success
    norm=2*k0*len(vs)
    def inv(k):
        if k<=fun(cold)[0]:return cold
        return brentq(lambda t:fun(t)[0]-k,cold,18000.)
    assert fun(18000)[0]>100+2*k0
    def marginal(k):
        return sum(sol.sol(min(limit,inv(k+2*k0)))-sol.sol(min(limit,inv(k))))/norm
    caps=[fun(6100*((obs+ndtri(.975)*err)**2-v*v)/7.1**2)[0] for v in vs]
    if name:print(name,'k0, Z0, caps','%.9g %.9g'%(k0,marginal(0)),*[ '%.9g'%x for x in caps])
    return marginal

A=build('Leo',leo,(0,2,4),7.1,.4)
B=build('LGS3',lgs,(0,3,6),9.1,.3)
def joint(K=100.,f=1.,g=1.):
    def kern(k):return A(f*k)*B(g*k)
    def area(end):
        return quad(kern,0,end,epsabs=1e-13,epsrel=5e-10,limit=200)[0]
    z=area(K)
    q=brentq(lambda x:area(x)-.95*z,0,K)
    print('kmax fLeo fLGS3 Z0 Z1 BF01 posterior95',K,f,g,
          *['%.8g'%x for x in (kern(0),z/K,kern(0)*K/z,q)])
for t in (1.,.1,.01,0.):joint(f=t,g=t)
joint(.1)
joint(f=0.)
joint(g=0.)

# Exploratory hot-tail and unresolved-width audits, retaining the Leo mixture.
def alt(a,b):
    return quad(lambda k:a(k)*b(k),0,100,epsabs=1e-11,epsrel=1e-9,limit=200)[0]/100
z = alt(A,B)
for limit in (7552,8000,10000):
    a = build('',leo,(0,2,4),7.1,.4,limit)
    b = build('',lgs,(0,3,6),9.1,.3,limit)
    print('T above, alternative fractions Leo, LGS',limit,
          '%.7f %.7f'%(1-alt(a,B)/z,1-alt(A,b)/z))
for v in (0,3,6):
    b = build('',lgs,(v,),9.1,.3)
    print('LGS fixed v, BF01',v,'%.8g'%(A(0)*b(0)/alt(A,b)))
