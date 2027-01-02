"""Independent sum over geometric descendants vs compound Poisson intensity and thermal flicker.
Explore the movement of excess and gain with lost angular modes.
"""
from math import exp,log,expm1,sqrt
from scipy.stats import nbinom,poisson,t
import numpy as np
def out(k,*xs):
    print(k,*['%.9g'%x for x in xs])
# For r roots the Yule channel gives r + failures before r successes, p=1/q.
# For j exponential intensity marks the rival gives gamma-Poisson (negative binomial) p=1/q.
def compare(mean,q,thermal):
    k=q-1
    r=np.arange(1,257)
    n=np.arange(129)[:,None]
    p=1/q
    if thermal:
        base=(mean/(1+mean))**r/(1+mean)
        first=1/(1+mean)
    else:
        base=poisson.pmf(r,mean)
        first=exp(-mean)
    yule=nbinom.pmf(n-r,r,p)@base
    yule[0]+=first
    if thermal:
        h=k+q*mean
        alt=q*mean/h*(h/(1+h))**n[:,0]/(1+h)
        alt[0]+=k/h
    else:
        w=mean*q/k
        alt=nbinom.pmf(n,r,p)@poisson.pmf(r,w)
        alt[0]+=exp(-w)
    assert abs(yule.sum()-1)<1e-10 and abs(alt.sum()-1)<1e-10
    assert max(abs(yule-alt))<1e-11
    out('mean q thermal P0 P1 P2 P3',mean,q,int(thermal),*yule[:4])
for q in (1.06,1.65):
    for m in (.001,.25,2.):
        for flag in [False,True]: compare(m,q,flag)
out('twelve comparisons passed. Maximum allowed bin error',1.e-11)
q=1.06
for D in [1,2,10,100,1000]:
    a=2/(D+1)
    b=6/((D+1)*(D+2))
    g=1+(q-1)*a
    f=2*(q-1)*a+2*(q-1)**2*b
    out('modes mean F2 lowerBoundF2_excessFano_at_eta_.4',D,g,f,2*(g-1),.4*f/g)
out('fully_collected_poisson_minimum_vs_geometric_Fano',1+.8*(q-1)/q,1+.8*(q-1))
out('one_seed_floor_vs_ordinary_three_upper',.059,4*.001)
out('cold_transfer_per_initial_active_energy',log(q),1-1/q,1-1/q-log(q))
out('mass_ratio_at_kappa_.01',sqrt(.98))
out('thermal_ratio_limit_for_6pct',1-1/q)
out('dark_ratio_shift_if_radiation_over_baryons_.01',-.01*log(q))
# Parent audit: use its logged estimator on the log scale and the actual Student pivot.
stat=(log(1.56/1.33)+.0130120)/.0212080
out('parent_t_df4_p',stat,2*t.sf(stat,4))
