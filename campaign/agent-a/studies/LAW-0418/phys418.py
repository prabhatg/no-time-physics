"""Independent ideal readout stress. No experimental observations.
tP and c in SI; 1064 nm optical timing, ν=429 THz matter.
The optical power is energy per detected sample divided by flight time.
"""
from math import log,sqrt,pi
from scipy.integrate import quad
from scipy.special import ndtri,spence
tp=5.391247e-44
c=299792458.
h=6.62607015e-34
nu=c/1.064e-6
g=1.
z0,z1=ndtri(.95),ndtri(.90)
def duration(s,v,spacing):
    # Joint Gaussian independent samples, common signal variance s, independent
    # readout variance v in EACH copy, large-sample power at one-sided size .05.
    k=((z0*v + z1*sqrt((s+v)**2+s*s))/s)**2
    return k,k*spacing
def broad(p,w):
    def C(x):
        if x<=0 or x>=1:return 0.
        if x<=p:return -x*log(p)
        return (x-p)*log((x-p)/(1-p))-x*log(x)
    def f(x):return ((C(x)-C(x-w))/w)**2
    a,e=quad(f,0,1+w,points=[p,p+w,w,1],epsabs=1.e-11,epsrel=1.e-11)
    assert e<1.e-9
    return a
def report(*a):print(*('%.8g'%x for x in a))
if __name__=='__main__':
    p=.5
    J=p*(log(p)**2+2*spence(p))
    assert abs(J-pi**2/12)<1.e-13
    w=.05
    W=broad(p,w)
    T=1000/c
    photons=10*T/(h*nu)
    signal=(2*pi*nu*g)**2*tp*T*W/5
    print('optical: seconds, J, broadened J, photons/sample, RMS rad, RMS m, correlated floor for 10% bias, samples, live seconds')
    report(T,J,W,photons,sqrt(signal),c*sqrt(signal)/(2*pi*nu),.1*signal*photons,*duration(signal,1/photons,T*(1+w)))
    T=1.
    signal=(2*pi*4.29e14*g)**2*tp*T*J/9
    print('matter: RMS rad, samples, live seconds')
    report(sqrt(signal),*duration(signal,3/1e5,T))
    r=.999
    amp=(1-r)*(1-.5*log(1-r))
    print('ideal common-history recycling: illustrative field survival, amplitude ceiling, power ceiling vs fresh DC')
    report(r,amp,amp**2)
