"""Individual and paired conditional coherences with independent time-bin forecasts."""
import numpy as np
from irregular import schedule,H
from meter import p,cfg,bins,gaps,reference,convolution
from output import save_table,axes,finish
rows=[];summary=[]
for prep,seed,d,g in schedule():
 paths=g.lengths()
 mass,moment=convolution(paths,H,0)
 mass=mass.real
 refmass=reference(g,0)[:,0].real
 height=max(k for dist in paths.values() for k in dist)
 for material,gap in gaps.items():
    omega=(1-cfg['lambda_travel'])*gap
    numerator=convolution(paths,H,omega)[0]
    ref=reference(g,omega)[:,0]
    local=[]
    for j,interval in enumerate([*zip(bins,bins[1:]),(0,bins[-1])]):
        sl=slice(None) if j==len(bins)-1 else slice(j,j+1)
        m=mass[sl].sum()
        if m<=0:
            continue
        mean=moment[sl].sum()/m
        z=ref[sl].sum()/refmass[sl].sum()
        expected=numerator[sl].sum()/m
        r=dict(preparation=prep,seed=seed,depth=d,material=material,gap=gap,aggregate=int(j==len(bins)-1),
               bin_lo=interval[0],bin_hi=interval[1],home_per_launch=p*m,mean_transit=mean,
               real=z.real,imag=z.imag,plus_X=(1+z.real)/2,plus_Y=(1+z.imag)/2,
               forecast_real=expected.real,forecast_imag=expected.imag,forecast_error=abs(z-expected),
               mean_rival_error=abs(z-np.exp(1j*omega*mean)),height=height,
               height_rival_error=abs(z-np.exp(1j*omega*height)))
        local.append(r)
    rows.extend(local)
    agg=local[-1]
    def wt(key):
        return sum(r[key]*r['home_per_launch'] for r in local[:-1])/agg['home_per_launch']
    summary.append(dict(preparation=prep,seed=seed,depth=d,material=material,
                        aggregate_forecast_error=agg['forecast_error'],weighted_bin_forecast_error=wt('forecast_error'),
                        aggregate_mean_rival_error=agg['mean_rival_error'],weighted_bin_mean_rival_error=wt('mean_rival_error')))
save_table('observations.csv',rows);save_table('scores.csv',summary)
assert all(r['aggregate_forecast_error']<.01 and r['weighted_bin_forecast_error']<.01 for r in summary)
fig,ax=axes()
for mat in gaps:
 ss=[r for r in summary if r['depth']==2 and r['material']==mat]
 ax.plot([r['seed'] for r in ss],[r['aggregate_mean_rival_error'] for r in ss],'o-',label=mat)
ax.axhline(.01,color='grey',ls='--')
finish(fig,ax,'Replacing accepted transit durations by their mean loses phase information','Local production seed, depth 2','Conditional complex-fringe error')
