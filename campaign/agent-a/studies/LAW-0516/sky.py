"""Sensitivity only, not a fit of the Vega data. Count rates are per detector."""
from math import pi,expm1,exp,sqrt,log
from scipy.integrate import quad
from scipy.special import j1
from scipy.stats import norm
def line(label,*xs):
    print(label,*['%.9g'%x for x in xs])
c=299792458.
dpc=7.68
D=dpc*3.085677581491367e16
z=expm1(70*dpc/1e6/(c/1000))
T=32.4*3600
R=334000.
eta=.045
F=2*R/eta
lam=416.06e-9
dl=.5e-9
nu=c*dl/lam**2
diam=.508
th=3.3e-3*pi/648000
u=pi*diam*th/lam
cut=norm.ppf(.995)
target=cut+norm.ppf(.90)
power=lambda s:norm.sf(cut-s)+norm.cdf(-cut-s)
line('D_m exposure_s gain_minus_one bandwidth_Hz',D,T,z,nu)
line('one_spatial_mode_disk_visibility_squared_at_maxbaseline',(2*j1(u)/u)**2)
line('incident_rate mean_occupation_per_pol detected_per_arm_pol',F,F/(2*nu),R/(2*nu))
line('stellar_shift_nm',lam*1e9*z)
area=2*z/F
line('additional_area_ps and sigma_for_power90_ps',area*1e12,area*1e12/target)
for factor in [1,2]:
    sig=area*factor/.12e-12
    line('area_factor sigma_units power time_multiplier',factor,sig,power(sig),(target/sig)**2)
for e in [eta,.2,1.]:
    rate=e*F/2
    exc=area*rate**2*T
    acc=rate**2*T*1e-9
    line('eff rate_per_arm pairs_per_mode pairs total_accidental sigma shot_snr power',e,rate,exc/(2*nu*T),exc,acc,sqrt(acc),exc/sqrt(acc),power(exc/sqrt(acc)))
line('auto_excess_per_arm and total Fano increments',eta*z,2*eta*z)
line('required area reduction at nominal reported uncertainty',target*.12e-12/area)
# Conditional Gaussian overlap for packet beginning distance l in front of aperture.
# w(l)=w0 sqrt(1+(l/zR)^2). Substitute l=zR tan(t) for stable path integration.
w0=1.
zr=pi*w0**2/lam
b=2*(diam/2/w0)**2
def mean_p():
    from math import atan,cos
    def f(t):
        v=cos(t)**2
        return -expm1(-b*v)/v if v else b
    return zr/D*quad(f,0,atan(D/zr),epsabs=1e-14)[0]
geom=mean_p()
bound=pi/2*zr/D*b
assert 0<geom<bound
line('Gaussian Rayleigh_range_m mean_sibling upper nominal_pairs upper_first_order_gain',zr,geom,bound,geom*area*R**2*T,z*bound)
line('no_local_H count_excess',0)
# Exploratory later Vega data. Use extremely favorable flux lower bound to avoid assuming
# detector efficiency or whether a quoted count is total or per-detector.
for rate,se in [(2.84e6,.020),(2.62e6,.016)]:
    line('otherVega_rate area_ps_if_F_is_rate sigma',rate,2*z/rate*1e12,2*z/rate*1e12/se)
