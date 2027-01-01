"""Offline LAW-0513 stellar veto. No Hubble value controls a model parameter."""
from math import pi, log, sqrt, exp, lgamma, comb
import numpy as np
from scipy.special import digamma, polygamma
from scipy.stats import chi2

# Derived numbers in published Table 2 order (70 stars), no exclusions.
# Consecutive pairs: 1e3*(log10(P/day)-1), 1e5*(mWH+3.26*log10(P/day)-15.898).
# https://content.cld.iop.org/journals/0004-637X/876/1/85/revision1/apjab1422t2_mrt.txt
pairs = """
482 -10068   367 -3558   566 -584   595 -10030   553 -1122   199 -9426   502 -10648
-172 -2772   134 10684   166 -4084   316 -5584   85 18010   161 -10914   -76 12424
35 4210   243 3818   29 654   101 5026   86 1136   348 5648   411 1586
-13 -5538   235 -8090   314 28964   203 13078   -29 6346   -132 -4132   -80 1820
111 4086   676 4876   104 4804   242 92   101 7326   22 -3728   492 1892
723 -21402   160 260   266 10216   482 -668   270 -5180   74 1324   -101 -11426
-166 4284   -162 7388   -138 12   -103 12822   -62 -3712   -170 11780   10 6360
-124 -3524   -211 4214   -88 -5288   -172 -2972   130 9180   123 1098   334 -5816
191 18266   504 -6696   144 -5756   -61 914   372 3772   118 10368   -218 732
-28 18772   -168 732   -115 11010   -111 -6086   -128 -5528   448 14748   -133 9542
"""
x, y = np.fromstring(pairs, sep=" ").reshape(70,2).T
x /= 1e3
y /= 1e5
clipped = np.ones(len(y),bool)
clipped[[23,35]] = False  # OGL0847, OGL0992
for keep in [np.ones(len(y),bool), clipped]:
    t,u=x[keep],y[keep]
    slope,intercept=np.polyfit(t,u,1)
    rms=np.sqrt(np.mean((u-slope*t-intercept)**2))
    print('N fixedSlopeSD fixedSlopeRMScentered slopeOLS rmsOLS',len(t),
          '%.9f %.9f %.9f %.9f'%(u.std(ddof=1),u.std(),slope-3.26,rms))
    assert rms < (.0865 if len(t)==70 else .0755)
assert abs(y.std(ddof=1)-.086)<.0005

a=2.5/log(10)
delta=.025/128
m=72.30/69.52
def bias(r):
    return log(r)-digamma(r)
def logcap(r):
    return r*(log(r)-1)-lgamma(r)-log(a)
def logbound(n,k,total,s,r):
    d=n-k
    return (log(comb(total,n))+.5*log(comb(n,k))+d*logcap(r)
            +d*log(s*sqrt(n*pi))-lgamma(1+d/2))

print('oneTail %.10g ratio %.9g minSD %.9g'%(delta,m,2*a*sqrt(log(m))))
assert bias(7)<2*log(m)<bias(6)
for r in [6,7]:
    v=polygamma(1,r)
    print('r',r,'logBias magBias SD Hratio densityCap',
          '%.10g %.10g %.10g %.10g %.10g'%(
              bias(r),a*bias(r),a*sqrt(v),exp(.5*bias(r)),exp(logcap(r))))
    assert 0<bias(r)<v/2
    for n,k,total,s in [(70,2,70,.0865),(70,2,100,.0865),
                        (70,4,100,.0865),(68,2,100,.0755)]:
        z=logbound(n,k,total,s,r)
        print('n rank pool',n,k,total,'upperP %.9g'%min(1,exp(z)))
        if n!=70 or k!=2:
            continue
        assert z<log(delta)
        d=n-k
        critical=s*exp((log(delta)-z)/d)
        sd90=critical*sqrt(n/chi2.ppf(.90,d))
        assert abs(logbound(n,k,total,critical,r)-log(delta))<1e-10
        print('criticalRMS sd90 %.9f %.9f'%(critical,sd90))
        for sigma in [.0865,.10,.15]:
            # Fixed, gain-blind completions under no added gain. No arbitrary
            # censoring is assumed for power. The null bound allows censoring.
            power=chi2.cdf(n*(critical/sigma)**2,d)
            lnpr=chi2.logcdf(n*(s/sigma)**2,d)
            print('sigma %.4f power %.9g logLRupper %.9g'%(sigma,power,z-lnpr))
# Host-shared log gain is invisible to a fitted intercept.
assert abs(np.std(y+1.7)-np.std(y))<1e-12
print('common offset leaves scatter unchanged')
# Stress the effect of gain-dependent initial selection. Bound requires
# independent thinning per source at fixed covariates and nuisance shifts.
z=logbound(70,2,100,.0865,6)
print('minimum conditional inclusion for cap test %.9g'%(exp((z-log(delta))/68)))
print('bound at 90 percent inclusion %.9g'%(exp(z-68*log(.90))))
