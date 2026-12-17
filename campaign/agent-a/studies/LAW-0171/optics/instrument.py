"""LAW-0171. One-sided strain PSD per Hz, geometry controls. Python >=3.10."""
import math as m
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize_scalar
import z3 as z

C=299792458
ell=8.10e-35
s=1/m.sqrt(3)
pi=m.pi

def sinc(q):
    return np.sinc(q/pi)

def sky(x,sep=0.,n=48):
    # Polar axis z. Complex D includes a common phase convention.
    t,w=roots_legendre(n)
    az=np.arange(4*n)*(2*pi/(4*n))
    zc=t[:,None]
    u,v=np.sqrt(1-zc**2)*np.array([np.cos(az),np.sin(az)])[:,None,:]
    def D(q):
        a,b=(x*q/s-x)/2,(x*q/s+x)/2
        return (.5*np.exp(1j*(x+a))*sinc(a)+.5*np.exp(1j*(-x+b))*sinc(b))
    power=np.abs(D(u)-D(v))**2*w[:,None]/(8*n)
    auto=power.sum()
    return auto,np.array([(power*np.cos(x*sep*q/s)).sum()/auto
                          for q in (u,(u+v)/m.sqrt(2),zc,(u-v)/m.sqrt(2))])

def radial(x,n=72):
    # Do angular integral analytically first.
    a,w=roots_legendre(n)
    r=(a+1)/2
    V=w*.5*np.cos(x*(1-r))
    return 2*V@(sinc((x/s)*(r[:,None]-r))-
                sinc((x/s)*np.hypot(r[:,None],r)))@V

def bounds():
    # Exact rationals. Coarse bounds using pi < 22/7 and sqrt(1/2)>7/10.
    g,p=z.Reals("g p")
    assertions=[
        ('white ASD > 20 x 1e-23', [g>z.Q(7,10),p>0,p<z.Q(22,7),
                                    g*z.RealVal("8.1e-35") <= p*C*z.RealVal("4e-44")]),
        ('2MHz coherence > 0.9978 all translations <= 0.9 m',
         [p>0,p<z.Q(22,7),g>=0,g<=z.Q(9,10),
          1-3*(2*p*2000000*g/C)**2/2<=z.Q(9978,10000)])]
    for title,cons in assertions:
        solver=z.Solver()
        solver.add(*cons)
        assert solver.check()==z.unsat
        print("VERIFIED Z3 negation unsat",title)

bounds()
for nats in (1,2):
    psd=m.sqrt(nats/2)*ell/(pi*C)
    print('CONDITIONAL white nats %d PSD %.7e ASD %.7e' % (nats,psd,m.sqrt(psd)))
Rpk=sky(2*pi*15.6e6*5/C)[0]
Spk=ell/(8*pi**2*C)
peak=minimize_scalar(lambda x:-radial(x),bounds=(.5,3),method='bounded')
print('CONDITIONAL first crest x %.6f, f @5m %.6f MHz, R %.7f, R(at nominal)/R(crest) %.7f' %
      (peak.x,C*peak.x/(2*pi*5e6),-peak.fun,-Rpk/peak.fun))
print("CONDITIONAL L[m],f[Hz],x,R,strain_ASD,displ_ASD,coherences[arm,+bisector,normal,-bisector],arm cross PSD [m^2/Hz]")
for L,f,d in ((4000,100,0),(39,2e6,.9),(5,15.6e6,1.5)):
    x=2*pi*f*L/C
    R,g=sky(x,d/L)
    assert abs(R-radial(x))<1e-13
    assert np.max(np.abs(g-sky(x,d/L,96)[1]))<1e-12
    assert np.min(g)>=1-(x*d/L/s)**2/2-1e-14
    h=m.sqrt(Spk*R/Rpk)
    print("%d %d %.8g %.8g %.7e %.7e"%(L,f,x,R,h,L*h),np.round(g,7),"%.7e"%((h*L)**2*g[0]))
print("VERIFIED angular/radial absolute agreement <1e-13 on 3 rows, overlap refinement <1e-12")
print("VERIFIED low x (1e-4) R/x^2 %.8f"%(sky(.0001)[0]/1e-8))
for x in (20,80,160,320):
    print("CONDITIONAL UV x %d xR/(pi*s) %.7f"%(x,x*radial(x,n=2*x+50)/(pi*s)))
