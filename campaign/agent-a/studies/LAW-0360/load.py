"""Finite loading and finite readout of one line. Calibration sees only elastic amplitudes."""
from math import sqrt,pi,exp,sin,cos,tan
from cmath import exp as cexp
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq,minimize_scalar
import numpy as np

def out(s,*a):
    print(s,*('%.10g'%x for x in a))
def integral(f,t):
    return quad(f,0,t,epsabs=2e-13,epsrel=2e-13)[0]
def shape(t,T):
    return sqrt(2/T)*sin(pi*t/T)
def amp(t,p,q,d,T):
    # dimensionless rotating frame f(t) real, z=G-i d
    z=p+q-1j*d
    k=pi/T
    return 2*sqrt(p/T)*(z*sin(k*t)-k*cos(k*t)+k*cexp(-z*t))/(z*z+k*k)
def scan(p,q,d,T,W):
    z=p+q-1j*d
    area=2*sqrt(2*T)/pi
    a=amp(T,p,q,d,T)
    # Integrated outgoing amplitude, computed directly, including the free tail.
    def b(t):return shape(t,T)-sqrt(2*p)*amp(t,p,q,d,T)
    f=integral(lambda t:b(t).real,T)+1j*integral(lambda t:b(t).imag,T)
    r=(f-sqrt(2*p)*a*(1-cexp(-z*W))/z)/area
    true=1-2*p/z
    assert abs(r-true-sqrt(2*p)*a*cexp(-z*W)/(z*area))<1e-11
    return r,true

def fit(vals,error):
    y=[1/(1-c) for c in vals]
    tol=[error/(abs(1-c)*(abs(1-c)-error)) for c in vals]
    A=((y[0]+y[1])/2).real
    B=-((y[0]+y[1])/2).imag
    C=((y[0]-y[1])/2).imag
    ep=sum(tol)/2
    assert A-ep>.5 and B>ep and C>ep
    # A=G/(2p), B=d/(2p), C=1/(2p)
    def interval(x):return np.array([(x-ep)/(C+ep),x/C,(x+ep)/(C-ep)])
    p=.5/np.array([C+ep,C,C-ep])
    return p,interval(A-.5),interval(B)

def evolution(p,q,d,T,W):
    z=p+q-1j*d
    G=p+q
    # Integrate linear evolution and fluxes independently of the analytic amplitude.
    def rhs(t,y):
        a=y[0];u=shape(t,T)
        return [-z*a+sqrt(2*p)*u,abs(u-sqrt(2*p)*a)**2,2*q*abs(a)**2]
    x=solve_ivp(rhs,(0,T),[0j,0j,0j],method='DOP853',atol=1e-13,rtol=1e-12)
    assert x.success
    a,ret,conv=x.y[:,-1]
    assert abs(a-amp(T,p,q,d,T))<1e-9
    store=abs(a)**2
    late=store*exp(-2*G*W)
    pump=ret.real+p/G*(store-late)
    pair=conv.real+q/G*(store-late)
    assert abs(pump+pair+late-1)<1e-9
    independently=integral(lambda t:2*q*abs(amp(t,p,q,d,T))**2,T)+q/G*(store-late)
    assert abs(pair-independently)<1e-9
    return pump,pair,late,pair+q/G*late
def threshold(p,q,goal):
    g=p+q
    if goal>=4*p*q/g**2:return np.inf
    k=sqrt(4*p*q/goal-g*g)
    return 2*np.arctan(g/k)/k
def maxprob(p,q,T):
    g=p+q
    k=brentq(lambda x:x*tan(x*T/2)-g,0,(pi-1e-8)/T)
    return 4*p*q/(g*g+k*k)
q=(1.468803456+1.224817898)/2.7
p=.60;d=.20
vals=[]
for w in [-1,1]:
    c,true=scan(p,q,d+w,4,6)
    y=1.001*c+1j*w*.00075
    assert abs(true-y)<.0021
    assert abs(abs(true)-abs(1-2*q/(p+q-1j*(d+w))))<1e-12
    vals.append(y)
    out('offset, measured Re Im, truncation, total error',w,y.real,y.imag,abs(c-true),abs(y-true))
P,Q,D=fit(vals,.0021)
for s,vec,t in [('pump',P,p),('loss',Q,q),('detuning',D,d)]:
    out(s+' low center high',*vec)
    assert vec[0]<=t<=vec[2]
T,W=4,2
p0=Q[1]
d0=d-D[1]
eps=.05+max(D[2]-D[1],D[1]-D[0])
delta=2.7e-6/4
out('settings p d, worst |d|, time D+W',p0,d0,eps,(T+W)/delta)
for tag,pp,dd,t,w in [('matched',p0,d0,T,W),('no_wait',p0,d0,T,0),
                         ('short',p0,d0,1,W),('detuned',p0,2,T,W),
                         ('overloaded',4,d0,T,W),('far',p0,20,T,W)]:
    val=evolution(pp,q,dd,t,w)
    out(tag+' pump, other, stored, final conversion, pulse upper',*val,maxprob(pp,q,t))
    assert val[-1]<=maxprob(pp,q,t)+1e-10
    if tag=='matched':actual=val[1]
pmin=.98*p0;pmax=1.02*p0
qmin,qmax=Q[0],Q[2]
gmin=pmin+qmin
lb=min(4*i*j/((i+j)**2+eps**2+(pi/T)**2) for i in [pmin,pmax] for j in [qmin,qmax])
late=exp(-2*gmin*W)
eta=.99
out('asymptotic lower, late upper, certified gated, per attempt',lb,late,.997*(lb-late),eta*.997*(lb-late))
out('mean energy, visible energy lower at carrier, leftover emitter',2.,2*eta*.997*(lb-late),2*(1-eta))
out('unseen half at same elastic response, visible',.5*actual)
out('T lower at .75 for given rates, physical',threshold(p0,q,.75),threshold(p0,q,.75)/delta)
out('T=1 upper optimizing pump',-minimize_scalar(lambda p:-maxprob(p,q,1),bounds=(.0001,50),method='bounded').fun)
out('Chebyshev norm tail at |nu|>100 and E<0', (pi/T/100)**2,(pi/T*delta/(2-eps*delta))**2)
def cdf(t):
    return t/T-sin(2*pi*t/T)/(2*pi)
def leak_rate(t):
    return eta*shape(t,T)**2/(2*(1-eta*cdf(t)))
out('max emitter rate, residual probability',-minimize_scalar(lambda t:-leak_rate(t),bounds=(0,T),method='bounded').fun,exp(-2*integral(leak_rate,T)))
for f in [.1,.5,.9]:
    out('tail after',f,(1-cdf(T*f)))
area=2*sqrt(2*T)/pi
tail=sqrt(1.6)*exp(-1.45*6)/(1.45*area)
budget=.001*(1+tail)+.00075+tail+.00025
assert budget<.0021
margin=.00025/sqrt(2)*area*sqrt(eta)/sqrt(10)
out('scan gate tail prior, aggregate disk, trials/quadrature',tail,budget,np.ceil(2*np.log(800)/margin**2))
shift=(p0-p)*2/sqrt(32)
out('load-induced detuning, uncorrected conversion',shift,evolution(p0,q,d0+shift,T,W)[1])
# Exact spectral first moment over the full (idealized) Markov frequency line.
# Integrate Lorentzian filtered envelope, whose Fourier power is normalized.
def spectral(nu):
    k=pi/T
    w=abs(nu)
    power=pi/(4*T)*np.sinc((w-k)*T/(2*pi))**2*4/(w+k)**2
    # |Fourier(sin)|^2/(2*pi) = 4*k^2*cos(nu*T/2)^2 / (pi*T*(k^2-nu^2)^2)
    return power
def beam(nu):
    return 4*p0*q/((p0+q)**2+(nu+d0)**2)
def spec(limit):
    # combined positive/negative contribution, integrated over a finite range
    dens=integral(lambda v:spectral(v)*(beam(v)+beam(-v)),limit)
    mom=integral(lambda v:v*spectral(v)*(beam(v)-beam(-v)),limit)
    return dens,mom
for lim in [50,100]:
    n,m=spec(lim)
    out('spectral cut, conversion, offset moment, converted energy',lim,n,m,2*n+delta*m)
    assert abs(n-evolution(p0,q,d0,T,W)[-1])<1e-8
