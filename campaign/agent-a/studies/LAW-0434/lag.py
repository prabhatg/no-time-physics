"""Conditional, retrospective timing comparison with an explicit source-delay prior."""
from math import pi,exp,sqrt
from scipy.special import ndtr,log_ndtr
from scipy.optimize import brentq
from scipy.integrate import quad
sigma=.05;obs=1.74
def G(t):return t*ndtr(t/sigma)+sigma*exp(-.5*(t/sigma)**2)/sqrt(2*pi)
for lo,hi in [(0,10),(-10,10)]:
    def cdf(x):return min(1.,max(0.,(G(x-lo)-G(x-hi))/(hi-lo)))
    def density(x):
        if x>(lo+hi)/2:x=lo+hi-x
        return (ndtr((x-lo)/sigma)-ndtr((x-hi)/sigma))/(hi-lo)
    a,b=[brentq(lambda t:cdf(t)-p,lo-3,hi+3) for p in (.025,.975)]
    print('source',lo,hi,'null limits %.9f %.9f p %.8f'%(a,b,2*min(cdf(obs),1-cdf(obs))))
    for mpc in [40,26]:
        time=mpc*3.0856775814913673e22/299792458
        for h in [0.,1.,-1.,10.,-10.]:
            delta=h*1e-15
            lag=time*delta/(1+delta)
            power=cdf(a-lag)+1-cdf(b-lag)
            # Independent integration over source delays.
            def reject(t):return ndtr((a-lag-t)/sigma)+ndtr((t+lag-b)/sigma)
            test=quad(reject,lo,hi,epsabs=1e-11,points=[x for x in (a-lag,b-lag) if lo<x<hi])[0]/(hi-lo)
            assert abs(power-test)<1e-9
            xx=obs-lag
            xx=min(xx,lo+hi-xx)
            # At or below midpoint, far tail subtraction is stable.
            ll=log_ndtr((xx-lo)/sigma)-log_ndtr((min(obs,lo+hi-obs)-lo)/sigma)
            from math import log1p
            def corr(x):return log1p(-exp(log_ndtr((x-hi)/sigma)-log_ndtr((x-lo)/sigma)))
            ll+=corr(xx)-corr(min(obs,lo+hi-obs))
            print('%d Mpc delta/1e-15 %g shift %.8f power %.9f logLR %.9g'%(mpc,h,lag,power,ll))
        # Proper alternative uniform in a fractional speed difference scaled by 1e-15.
        def alt(x):return density(obs-time*1.e-15*x/(1+1.e-15*x))
        bf=density(obs)/(quad(alt,-10,10,epsabs=1e-11,points=[(obs-t)/(time*1.e-15) for t in (lo,hi)])[0]/20)
        print('BF zero vs uniform ±1e-14 %.8f'%bf)
