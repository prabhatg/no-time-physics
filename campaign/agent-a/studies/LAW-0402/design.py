"""Power and normalized evidence forecasts only. No candidate observations."""
from scipy.stats import norm
from scipy.optimize import brentq
from math import sqrt, exp, log, pi, hypot
crit=norm.isf(.025)
def power(z):return norm.sf(crit-z)+norm.cdf(-crit-z)
z90=brentq(lambda z:power(z)-.90,2,5)
print('absolute miss / total SE for 90 percent %.7f'%z90)
u=.0852
x=(1-sqrt(1-u))/2
print('reactor x, TM1 and TM2, propagated TM1 sd',
      *('%.7f'%v for v in [x,1-2/(3*(1-x)),1/(3*(1-x)),.0024/(6*(1-x)**2*sqrt(1-u))]))
print('one horizon cycle %.7f'%(299792458*67400/3.085677581491367e22*sqrt(.685)/(2*pi)*1e10))
def row(name,t,s,d):
    def ratio(r):return norm.pdf(r/s)*hypot(t,s)/(norm.pdf(r/hypot(t,s))*s)
    print(name,*('%.7g'%v for v in [t,s,d,ratio(0),ratio(d),power(d/s),abs(d)/z90]))
print('option tau s delta lock/free(0) lock/free(delta) power maxSE90')
for s in [.08,.20]:
    for d in [.28,log(1.2/.8626)]:row('galaxy',.5,s,d)
for d in [-.021,-.010]:row('TM1',.05,.006,d)
for d in [3.5e-22,1e-22]:row('neutron',1e-21,1e-22,d)
for t in [1e-21/3,3e-21]:row('neutron',t,1e-22,3.5e-22)
print('GeV budget target 1% log miss at 178, total, theory left for instrument .05')
ceiling=178*.01/z90
print('%.6f %.6f'%(ceiling,sqrt(ceiling**2-.05**2)))
for dm in [1,1.78,4,5.6]:
    print('miss, max total SD, power for .05 measurement + .5 theory',
          '%.2f %.6f %.5f'%(dm,dm/z90,power(dm/hypot(.05,.5))))
