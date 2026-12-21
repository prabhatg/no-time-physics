from math import sqrt,exp
from gas import cap,n,hbar,m
from scipy.integrate import quad
k=cap()
H=67.4*hbar/3.0856775814913673e19
def out(tag,*args):print(tag,*['%.8g'%x for x in args])
sigma=k/m**2/hbar
out('clock stdev,mean, crossover',sigma,1.5*sigma,(.0017752*2**16/sigma)**2)
out('fractional common rms, cold mass lower GeV, light edge kmax',sqrt(6*k/m**2/H),sqrt(6*k/H*1e6),1.97327e-12**2*1e-6*H/6)
out('relic k for .01 eV per Hubble at .05 eV, cosmological H ceiling rescale',1e-11*5e-11*H/3,3.87e-11*k/4.293665e-53)
out('alpha COM k for 1 MeV, 4-body internal eV per Hubble',3.727*.001*H/3,9*k/m/H*1.e9)
# finite escape and collisions, assumed hard sphere cross sections
for s in (1e-19,1e-17,1e-15):
    tau=n*s*350*3.085677581e18
    out('cm² optical depth, random path full mixing, competing escape',s,tau,1-exp(-tau),tau/(1+tau))
# Quantile slab, R/2 independent witnesses, R/2 candidate events.
# Compute ideal bias for the shrinking band and shell classification scale.
from scipy.special import beta
def phi(s):return 1-.75*s+s**3/16
from scipy.optimize import brentq
D=12
T=.85
d=.2
p=.5**D
def uvar(u):return u**(-3/D)*(1-u**(1/D))**3/(D*beta(D-3,4))
def tag(u):return ((T-u**(1/D))/(1-u**(1/D)))**3
def lens(u):return tag(u)*phi(d/(T-u**(1/D)))
for e in (32,48,64,80,96,112):
    R=2.**e
    w=.75*p*(R/2**32)**(-1/6)
    def mean(g):return quad(lambda s:uvar(p+w*s)*g(p+w*s),-1,1,epsrel=1.e-12)[0]*w
    N,A,B=[mean(g) for g in (lambda x:1,tag,lens)]
    y=(A/N)**(1/3)
    r=brentq(lambda s:phi(s)-B/A,0,2,xtol=1.e-15)*y/(1-y)
    out('logR slab_halfwidth ideal_count noiseless_bias noise_scale boundary_scale',e,w,R*N/2,r-d/(1-T),sqrt(2/(R*N)),sqrt(2*p*(1-p)/R)/w)
assert abs(r-d/(1-T))<1e-9 and T-d/2>.5 and d/2<=1-T
