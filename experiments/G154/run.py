"""Solve the Jacobi equation on a constant-curvature spatial slice."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from output import axes,finish,save_table

def radius(chi,K):
    if abs(K)*chi**2<1e-7:
        return chi*(1-K*chi**2/6+K**2*chi**4/120)
    root=np.sqrt(abs(K))
    return (np.sin(root*chi) if K>0 else np.sinh(root*chi))/root

rows=[]
for b in (0.,.2,1.):
    for t in (.5,1.):
        chi=np.log1p(b*t)/b if b else t
        for K in (-.6,0.,.6):
            result=solve_ivp(lambda x,s:[s[1],-K*s[0]],(0,chi),[0.,1.],
                             method='DOP853',rtol=2e-13,atol=2e-15)
            rod=.02
            theta=rod/result.y[0,-1]
            observed=rod/theta
            inferred=brentq(lambda k:radius(chi,k)-observed,-1,1,xtol=5e-15)
            rows.append(dict(b=b,t_obs=t,K=K,chi=chi,ratio=1+b*t,drift=0.,rod=rod,
                             angle=theta,observed_DA=observed,inferred_K=inferred,
                             signed_length_shift=observed-chi,rival_fraction=abs(chi/observed-1),
                             analytic_DA=radius(chi,K)))
save_table('observations.csv',rows)
assert max(abs(r['inferred_K']-r['K']) for r in rows)<1e-8
assert all(-r['K']*r['signed_length_shift']>0 for r in rows if r['K'])
assert all(r['rival_fraction']>.02 for r in rows if r['t_obs']==1 and r['b']==1 and r['K'])
fig,ax=axes()
for K in (-.6,0.,.6):
    rr=[r for r in rows if r['K']==K and r['t_obs']==1.]
    ax.plot([r['b'] for r in rr],[r['signed_length_shift'] for r in rr],'o-',label=f'K = {K:g}')
finish(fig,ax,'Spatial curvature moves the angular rod in opposite directions','Scale-factor increase b','Angular distance minus flat prediction [length]')
