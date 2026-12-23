"""Power-law translation and sensitivity examples. No observed signed fit available."""
from math import pi,sqrt,exp
from scipy.stats import norm
from scipy.integrate import quad
def emit(name,*v):
    print(name,*(f'{x:.9g}' for x in v))
d=.2958828982
a=4*d/3
b=a/1000 # beta_2 per micrometer
emit('potential force beta_per_um',a,2*a,b)
emit('Hoyle 68pct scale um',.0036/b)
emit('conditional point 1pct at 52 um',.01*52/(2*a))
# A bound alone does not provide the likelihood. Synthetic centered normal for forecasts.
sig=.0036/b
emit('forecast Fisher per um squared, 99pct power shift um',1/sig**2,2*norm.ppf(.99)*sig)
for U in [.1,1,10]:
    Z=quad(lambda x:exp(-x*x/(2*sig**2)),0,U)[0]/U
    Q=sig*norm.ppf(.5+.95*(norm.cdf(U/sig)-.5))
    assert abs(quad(lambda x:exp(-x*x/(2*sig**2)),0,Q)[0]/U/Z-.95)<1e-10
    emit('forecast U BF_GR 95pct_um power_at_U',U,1/Z,Q,norm.cdf(U/sig-norm.ppf(.99)))
# Conditional small-correction scales for L=10 micrometers.
L=1e-5
emit('at 10 um Cassini local |gamma-1| at 1e9 m',2*d*L/3e9)
emit('at 10 um static force at 9e8 m',2*a*L/9e8)
emit('at 10 um power f=2/8834 Hz',25*pi/72*d*L*(4*pi/8834)/299792458)
for name,x,s in [('cassini',2.1e-5,2.3e-5),('pulsar',-37e-6,63e-6)]:
    emit(name+' GR z and relative density to peak',x/s,exp(-.5*(x/s)**2))
# Three independent binary trials for a prospective overlap check.
emit('late vote rate under independent p=.02 per launch',3*.02**2-2*.02**3)
