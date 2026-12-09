from common import *
from scipy.integrate import quad
RULES=[('mass_sheet','fixed_lens'),('mass_sheet','fixed_lens'),('mass_sheet','fixed_lens'),
       ('mass_sheet','fixed_lens'),('adiabatic','constant','mild')]
def run(i,rule):
    if i==4:
        # Use the published non-Gaussian interval directly, scoring membership
        # about its midpoint solely to fit the common scoring representation.
        yield 'HFLS3_z6.34','CMB_temperature_K',(16.4+30.2)/2 if rule=='observe' else 2.7255*(7.34**{'adiabatic':1.,'constant':0.,'mild':.94}[rule]),(30.2-16.4)/2
        return
    for source,lam in product((.25,.60),(.72,1.,1.21)):
        q=1. if rule=='fixed_lens' else lam
        # Start with a singular isothermal sphere in Einstein angular units.
        y=q*source
        def alpha(x):return q*np.sign(x)+(1-q)*x
        def psi(x):return q*abs(x)+(1-q)*x*x/2
        if rule=='observe':
            xp=brentq(lambda x:x-alpha(x)-y,.00001,6)
            xm=brentq(lambda x:x-alpha(x)-y,-6,-.00001)
            delay=(.5*(xm-y)**2-psi(xm))-(.5*(xp-y)**2-psi(xp))
            eps=1e-5
            det=(1-(alpha(xp+eps)-alpha(xp-eps))/(2*eps))*(1-alpha(xp)/xp)
            mag=1/abs(det)
        else:
            xp=source+1;xm=source-1;delay=2*q*source
            mag=(1+1/source)/q**2
        vals=[{'image_time_delay':delay},{'delay_with_rescaled_distance':delay/q},
              {'image_separation':xp-xm},{'absolute_magnification':mag}][i]
        yield from yield_values(name(source,lam),vals)
