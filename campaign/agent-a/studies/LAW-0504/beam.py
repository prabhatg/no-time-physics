"""Free-space energy budget, SI. Rodenbeck et al., DOI 10.1109/JMW.2021.3130765."""
from math import hypot, pi, sqrt
from statistics import NormalDist

h,c,g = 6.62607015e-34,299792458.,4
def ceiling(freq,states=g):
    return (4*pi/81)*states*h*freq**4/c**2
def finite(freq,w,l,t):
    # Conditional finite periodic transverse-area and time channel count.
    L=2*h*freq/3
    dt=h/t
    dp=.5*h*hypot(1/w,1/l)
    u=(dt+c*dp)/L
    return 1+4*u+6*u*u+12*(dt/L)*u*u

def report(tag,**values):
    print(tag,' '.join('%s=%.9g'%(k,v) for k,v in values.items()))

def compare(tag,f,w,l,t,r,dc,rf):
    a=w*l
    frac=t*r
    floor=dc*frac/a
    cap=ceiling(f)
    F=finite(f,w,l,t)
    R=floor/cap
    report(tag,area=a,duty=frac,load_W=dc*frac,efficiency=dc/rf,load_per_m2=floor,
           RF_per_m2=rf*frac/a,cycles=f*t,cap=cap)
    report('ratios',load_avg=R,RF_avg=rf*frac/(a*cap),load_in_pulse=dc/(a*cap),
           allowance=F,avg_after_allowance=R/F)
    assert abs(cap - h*f/2 * g*pi/(3*h**3*c*c)*(2*h*f/3)**3) < 1.e-13*cap
    return R,F
# HUSIR: section II C, IV D. DC from reported LED load. Width, repetition and RF as reported.
f=10.5e9
w,l=2.06,2.19
t,r=.001638,50.
dc,rf=1050.,1733.
R,F=compare('HUSIR',f,w,l,t,r,dc,rf)
a=w*l
power=dc*t*r
flux=power/a
report('HUSIR',per_pulse_J=dc*t,quanta_per_sec=power/(h*f),absorbed_P_over_c=power/c,
       load_W_allowed=ceiling(f)*a,load_W_allowed_finite=F*ceiling(f)*a)
report('HUSIR evasions',required_area=R*a,min_states=R*g/F,min_freq=f*R**.25,
       min_energy_factor=R**(1/3),cancel_fraction=1-R**(-1/3),
       max_pair_count_fraction=R**(-.25))
report('instrument stress',larger_area_1km2=power/(1.e6*ceiling(f)),
       thousandfold_power_cut=R/1000,
       compound=R/(1000*1.e4*2**4*4*2))
report('controls',zero=0,dilute_over_cap=.01,measured_RF_ratio_to_load=rf/dc,
       max_SE_W_normal_design=(power-a*F*ceiling(f))/
       (NormalDist().inv_cdf(1-.025/4)+NormalDist().inv_cdf(.90)))
# Blossom Point: section II A-B and IV A-B. Typical maximum pulse parameters only.
# 9.73 GHz is the calibration frequency. Use it instead of the nominal 9.7 GHz for a higher cap.
B,_=compare('Blossom-illustrative',9.73e9,2.04,2.18,1e-6,604,1649.,2265.)
report('Blossom',horizontal_efficiency=1581/2229,typical_max_duty=.000604,
       max_duty_for_P=.000604/B)
# Synthetic Fermi filling, midpoint energies, average energy normalized by EF.
for n in (16,256,4096,8192):
    N=sum(((i+.5)/n)**2 for i in range(n))/n
    E=sum(((i+.5)/n)**3 for i in range(n))/n
    report('Fermi control',bins=n,number_integral=N,mean=E/N)
assert abs(E/N-.75)<1.e-8
