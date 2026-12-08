"""Infer angular-diameter distance from a calibrated comoving source arc."""
import numpy as np
from scipy.integrate import solve_ivp
from history import scale,slope
from output import axes,finish,save_table

nodes,weights=np.polynomial.legendre.leggauss(48)
rows=[]
for b in (0.,.2,1.):
    rival=(np.log1p(b)/b) if b else 1.
    for law in ('linear','exponential','bump'):
        a=lambda t:scale(t,b,law)
        chi=solve_ivp(lambda t,x:[1/a(t)],(0,1),[0.],method='DOP853',
                      rtol=2e-13,atol=2e-15).y[0,-1]
        forecast=.5*(weights@(1/a((nodes+1)*.5)))
        exact=rival if law=='linear' else (b/((1+b)*np.log1p(b)) if b else 1.)
        if law!='bump':
            assert abs(chi-exact)<1e-9
        for rod in (.01,.02):
            theta=rod/(a(0)*chi)
            rows.append(dict(history=law,b=b,rod=rod,angle=theta,measured_DA=rod/theta,
                             forecast_DA=forecast,linear_rival_DA=rival,
                             ratio=a(1)/a(0),drift=(slope(1,b,law)-slope(0,b,law))/a(0),
                             absolute_error=abs(rod/theta-forecast)))
save_table('observations.csv',rows)
assert max(r['absolute_error'] for r in rows)<1e-9
at={r['history']:r for r in rows if r['b']==1 and r['rod']==.01}
assert abs(at['linear']['measured_DA']-at['bump']['measured_DA'])>.005
for k in ('ratio','drift'):
    assert abs(at['linear'][k]-at['bump'][k])<1e-12
for a,c in zip(rows[::2],rows[1::2]):
    assert abs(a['measured_DA']-c['measured_DA'])<1e-10
fig,ax=axes()
for law,style in [('linear','o-'),('exponential','s-'),('bump','x--')]:
    rr=[r for r in rows if r['history']==law and r['rod']==.01]
    ax.plot([r['b'] for r in rr],[r['measured_DA'] for r in rr],style,label=law)
finish(fig,ax,'The angular rod resolves the hidden expansion history','Scale-factor increase b','Angular-diameter distance [calibrated length]')
