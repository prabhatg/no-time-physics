"""All phases in radians except neutron period (degrees). No pooling."""
import math
from math import pi, sqrt, log, exp
from scipy.special import logsumexp, ndtr, ndtri
import csv
z=ndtri(.995)
def residual(x,m,wrap):
    return math.remainder(x-m,2*pi) if wrap else x-m
def lp(x,m,s,wrap,terms=10):
    a=residual(x,m,wrap)
    wt=range(-terms,terms+1) if wrap else (0,)
    return float(logsumexp([-.5*((a+k*2*pi)/s)**2 for k in wt]))-log(s*sqrt(2*pi))
def window(m,mu,s,wrap):
    # exact mass within z*s of mu for a draw centered at m
    if wrap and z*s>=pi:return 1.
    d=residual(mu,m,wrap)
    return sum(ndtr((d+k*2*pi)/s+z)-ndtr((d+k*2*pi)/s-z)
               for k in (range(-10,11) if wrap else (0,)))
def assess(name,x,err,m,r,wrap=True):
    for stress in [1.,sqrt(2),2.]:
        s=stress*err
        a,b=[lp(x,mu,s,wrap) for mu in (m,r)]
        for mu in (m,r):
            assert abs(lp(x,mu,s,wrap,20)-lp(x,mu,s,wrap))<1e-10
        good,bad=[abs(residual(x,mu,wrap))/s for mu in (m,r)]
        power=1-window(m,r,s,wrap)
        size=1-window(r,r,s,wrap)
        dec=good<=z<bad and a-b>=log(100) and power>=.95
        print('%s x%.4g z %.5g %.5g log10B %.7g vsMix %.7g size %.6g power %.7g chooseFirst %s'%(
            name,stress,good,bad,(a-b)/log(10),exp(log(2)+a-logsumexp([a,b])),size,power,dec))
        if wrap and stress==1.:
            af,bf=[float(logsumexp([lp(x,mu,s,True),lp(x,-mu,s,True)])) for mu in (m,r)]
            print('  orientation averaged log10B %.7g excess offset to 99%% threshold %.6g radians'%(
                (af-bf)/log(10),max(0,(bad-z)*s)))
with open('phases.csv') as f:
    for row in csv.DictReader(f):
        x,err,m,r=map(float,[row[k] for k in ('observed','error','target','other')])
        unit=row['unit']
        scale=2*pi if unit=='cycles' else 1
        if unit=='rad95':err/=ndtri(.975)
        assess(row['test'],x*scale,err*scale,m*scale,r*scale,unit!='deg')
# Previously sign-constrained fits. Effect scale only.
for name,tc,td in [('gas',20,1300),('scintillator',19,330)]:
    print(name,'D approximate %.8f exact convolution %.8f'%(tc/(2*td),tc/(2*math.hypot(tc,td))))
# Common offset uniform on circle erases all angular discrimination.
for m in [0.,pi,2*pi/3,-.8*pi]:
    val=sum(exp(lp(.23,m+j*2*pi/4096,.04,True)) for j in range(4096))/4096
    assert abs(val-1/(2*pi))<1e-10
print('uniform offset B=1')
# Circuit test on raw phase shifts uses independently supplied coupling
for nu,kappa,charge,baseline in [(1/15,.17,.2,.4),(1/15,.17,.17,.4),(1/15,.08,.2,.4)]:
    correction=kappa*charge**2/nu
    print('coupling %.2f charge %.2f raw target %.6f corrected %.6f residual %.4f'%(
         kappa,charge,baseline+correction,-.53+correction,(.53-baseline-correction)/.05))
# Negative and positive controls for decision
assess('injected fit',.0,.2,0.,pi)
assess('injected reversal',pi,.2,0.,pi)
assess('midpoint',pi/2,.2,0.,pi)
