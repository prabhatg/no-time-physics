"""The LAW-0340 continuum with a specified two-body source and FLRW dilution."""
from math import pi,exp,log,sqrt,hypot
from scipy.special import expi
from scipy.integrate import quad
def fmt(*vs):
    print(' '.join('%.9g'%x if not isinstance(x,str) else x for x in vs))
def nu(t):
    if t==0: return .75
    x=t/2
    f=(3-x)*exp(-x)
    return (1-x/3)*f/((-2+x+x*f*expi(x))**2+(pi*x*f)**2)
def integrate(f,pts):
    return sum(quad(f,a,b,epsabs=2e-13,epsrel=2e-12,limit=200)[0]
               for a,b in zip(pts,pts[1:]))
nodes=[0,.01,.1,1.,6.,20.,70.,150.]
mu=integrate(nu,nodes)
fmt('dimensionless continuous weight thru 150, threshold',mu,nu(0))
assert abs(mu-3)<1e-8
rho_bs=.0224*1.054e-5/2891
fmt('observed CDM/b, baryon energy per entropy GeV',.12/.0224,rho_bs)
def low(E,K):
    r=(E/K)**2
    def integrate_y(F,U=1):
        return integrate(lambda y:2*y*(1-y*y)*nu(r*y*y)*F(y),
                         sorted(set([0,1,min(.01,1/U),.1])))
    w0=integrate_y(lambda y:1)
    mean=lambda F,U=1:integrate_y(F,U)/w0
    f=w0*r
    f0=3*r/8
    assert abs(f/f0-1)<.05
    mass=mean(lambda y:y)
    other=mean(lambda y:(1-y*y)/2)
    fmt('parent GeV, rate, rateIR, m/E, companionEnergy/E',E,f,f0,mass,other)
    def energy(U):
        return mean(lambda y:hypot(y,(1-y*y)/(2*U)),U)
    assert abs(energy(1)+other-1)<1e-10
    for U in [1,10,1000,1e6]:
        en=energy(U)
        w=mean(lambda y:((1-y*y)/2)**2/hypot(y,(1-y*y)/(2*U)),U)/(3*en*U**2)
        step=1e-4
        diff=(log(energy(U*exp(step)))-log(energy(U*exp(-step))))/(2*step)
        assert abs(diff+3*w)<1e-8
        if U>=1000:assert w<1e-5 and abs(en/mass-1)<1e-5
        fmt('a/ai, energy/E, w, w*(a/ai)^2',U,en,w,w*U**2)
    for T in [.01,.1,1.]:
        ratio=.75*T*(f*mass)/(1+f*other)/rho_bs
        fmt('T GeV, conditional cold/b, within factor two, SA x diagnostic',T,ratio,
            str(2.7<=ratio<=10.8),f0*T/.75e-9)
def high(E,K):
    r=(E/K)**2
    assert r>150
    def F(fn):
        return integrate(lambda t:nu(t)*(1-t/r)*fn(t/r),nodes)
    f=F(lambda y:1)
    e=F(lambda y:(1+y)/2)
    p=F(lambda y:(1-y)**2/(6*(1+y)))
    assert abs(f-3)<1e-5 and p/e>.33
    fmt('high parent GeV rate, invalidIR, mean m GeV, w at creation',E,f,3*r/8,E*F(sqrt)/f,p/e)
for k in [1e-19,1e-22,1e-25]:
    K=1.973269804e-16/k
    L=K*sqrt(2/(3*pi))
    fmt('k m, K GeV, SA Lambda GeV, Wf(0+) GeV^-2',k,K,L,1/L**2)
    for E in (10.,100.):low(E,K)
    high(2.435e13,K)
fmt('IR analytic w_birth and late w*U^2',4*log(2)-8/3,2/7)
