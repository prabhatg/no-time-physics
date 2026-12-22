"""Gaussian summary recast and prospective SI scale only."""
from math import pi, exp,sqrt,log
from scipy.integrate import quad
from scipy.special import ndtri,ndtr
def fmt(*v):return ' '.join('%.10g'%x for x in v)
# Bertotti et al. Nature 425, 374 (2003), gamma-1. No independent raw fits.
y=2.1e-5;sd=2.3e-5
g=lambda a:-2*a/(1+a)
ll=lambda a:((y/sd)**2-((y-g(a))/sd)**2)/2
z=ndtri(.95);k=z+ndtri(.90)
def endpoint(d):return d/(2-d)
print('Cassini z upper95 alpha90',fmt(y/sd,endpoint(z*sd-y),endpoint(k*sd)))
for a in [0,1.e-5,1/3]:
 print('alpha, gamma minus one, logLR vs GR, rejection',fmt(a,g(a),ll(a),ndtr(-g(a)/sd-z)))
for top in [1.,.001]:
 for m in [1,2]:
    B=(sd/top)**(1/m)*quad(lambda t:exp(ll(sd*t**m)),0,min(top/sd,50)**(1/m),epsabs=1.e-14)[0]
    print('prior top, power on uniform variate, free/GR, GR/free',fmt(top,m,B,1/B))
# Delva et al., PRL 121 231101 (2018), fractional redshift anomaly.
y=.19e-5;sd=2.48e-5
print('Galileo z, two-sided p, size=power any universal, BF',fmt(y/sd,2*ndtr(-abs(y/sd)),.05,1))
# Additional phenomenological anomaly parameter, two sided 5% and 90% power.
print('detectable redshift anomaly approx',fmt((ndtri(.975)+ndtri(.90))*sd))
c=299792458.;r=1000.;G=6.67430e-11;tp=5.391247e-44
wc=2*pi*429e12
def f(x):return (1+x)*exp(-x)
a=1.e-6
print('band Hz, time unit s',fmt(*[x*c/(2*pi*r) for x in [.05,1,30]],r/c))
for h in [0,1]:
    m=sqrt(2)
    K=lambda x:f(x)-f(m*x)/m**3
    D1=a*K(h)
    D2=a*K(2*h)
    print('mass, D1 m/s², D2 m/s², scaled difference m/s², redshift, four-site rms (full p)',fmt(h,G/r**2*D1,G/(2*r)**2*D2,G/r**2*(D1-D2),G*a/(r*c*c)*(exp(-h)-exp(-2*h)/2),wc*tp*sqrt(a*f(h))))
    if h:
        # At x=2, one-sided full differential fractional PSD per Hz.
        from math import sin
        u=sqrt(4-h*h)
        psd=4*tp**2*c/r*a*(u-sin(u))
        print('x=2 ASD, required accel SD for scaled difference, redshift SD',fmt(sqrt(psd),G/r**2*(D1-D2)/k,G*a/(r*c*c)*(exp(-h)-exp(-2*h)/2)/k))
        # ideal readout, compare dark event to absolute zero, Gaussian phase
        V=(wc*tp)**2*a*f(h)
        print('variance, ideal single dark probability, 90 percent at least one',fmt(V,V/4,4*log(10)/V))
