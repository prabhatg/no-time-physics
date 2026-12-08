"""Infer spectroscopic drift from emitted and received crest-event separations."""
from functools import lru_cache
from scipy.integrate import quad
from scipy.optimize import brentq
from history import scale, slope
from output import save_table, axes, finish

def read_case(b,history):
    def ray(lo,hi):
        return quad(lambda t:1/scale(t,b,history),lo,hi,epsabs=2e-14,epsrel=2e-14)[0]
    chi=ray(0,1)
    @lru_cache(None)
    def emission(arrival):
        return brentq(lambda t:ray(t,arrival)-chi,-0.05,0.05,xtol=6e-16)
    ratio=scale(1,b,history)/scale(0,b,history)
    analytic=ratio*slope(1,b,history)/scale(1,b,history)-slope(0,b,history)/scale(0,b,history)
    rows=[]
    for h in (.002,.001,.0005):
        def period(o):
            return (2*h)/(emission(o+h)-emission(o-h))
        z0=period(1.)
        drift=(period(1+h)-period(1-h))/(2*h)
        rows.append(dict(history=history,b=b,step=h,source_chi=chi,
                         emit_early=emission(1-2*h),emit_center=emission(1),emit_late=emission(1+2*h),
                         period_ratio=z0,forecast_ratio=ratio,drift=drift,forecast_drift=analytic,
                         rival_drift=0.,absolute_error=abs(drift-analytic)))
    return rows

rows=[r for b in (0.,.2,1.) for law in ('linear','exponential','bump') for r in read_case(b,law)]
save_table('observations.csv',rows)
finest=[r for r in rows if r['step']==.0005]
assert all(abs(r['period_ratio']-r['forecast_ratio'])<2e-5 and r['absolute_error']<2e-5 for r in finest)
assert abs(next(r['drift'] for r in finest if r['b']==1 and r['history']=='exponential'))>.05
for b in [0.,.2,1.]:
    d={r['history']:r['drift'] for r in finest if r['b']==b}
    assert abs(d['linear']-d['bump'])<2e-5
fig,ax=axes()
for law,style in [('linear','o-'),('exponential','s-'),('bump','x--')]:
    ss=[r for r in finest if r['history']==law]
    ax.plot([r['b'] for r in ss],[r['drift'] for r in ss],style,label=law)
finish(fig,ax,'The second clock reading resolves only some histories','Scale-factor increase b','Period-ratio drift per observer proper-time unit')
