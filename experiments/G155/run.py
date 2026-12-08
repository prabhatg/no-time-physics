"""Recover a spatial separation from two labeled intervals of the same event set."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from diamond import eta,scale,cosmic,sprinkle
from output import axes,finish,save_table

def overlap(d,b,law):
    chi=eta(1.,b,law)
    if d>=chi:
        return 0.
    # These cuts are the two edge crossings and the conformal midpoint of the overlap.
    cuts=[cosmic(s,b,law) for s in (d/2,chi/2,chi-d/2)]
    def integrand(t):
        y=eta(t,b,law)
        return scale(t,b,law)*max(0.,2*min(y,chi-y)-d)
    return quad(integrand,cuts[0],cuts[2],points=[cuts[1]],epsabs=1e-13)[0]

samples=[]
rows=[]
for hi,(law,b) in enumerate([('linear',0.),('linear',1.),('exponential',3.)]):
    chi=eta(1.,b,law)
    for si,fraction in enumerate((0.,.2,.55,1.1)):
        true=fraction*chi
        seed=155000+10*hi+si
        rng=np.random.default_rng(seed)
        total=0
        hits=0
        for i in range(48):
            y,x=sprinkle(rng,8000,b,law)
            # Worldlines and the spatial coordinates are hidden from the reader.
            # x,y are used solely for causal membership in the second interval.
            count=np.count_nonzero(abs(x-true)<np.minimum(y,chi-y))
            samples.append(dict(history=law,b=b,group=si,seed=seed,rep=i,n_A=len(x),n_AB=count))
            total+=len(x)
            hits+=count
        f=hits/total
        flat=1-np.sqrt(f)
        norm=overlap(0.,b,law)
        estimate=chi if hits==0 else (0. if hits==total else
                 brentq(lambda d:overlap(d,b,law)/norm-f,0.,chi,xtol=4e-14))
        rows.append(dict(history=law,b=b,group=si,seed=seed,d_over_chi=fraction,
                         n_A=total,n_AB=hits,overlap_fraction=f,continuum_fraction=overlap(true,b,law)/norm,
                         radius_limit=chi,emission_distance=true,reception_distance=true*(1+b),
                         flat_ruler=flat,history_ruler=estimate,flat_signed_error=flat-true,
                         history_signed_error=estimate-true,censored=hits==0))
save_table('observations.csv',rows)
save_table('samples.csv',samples)
assert all(r['flat_ruler']==0 and r['history_ruler']==0 for r in rows if r['group']==0)
assert all(r['censored'] and r['n_AB']==0 for r in rows if r['group']==3)
interior=[r for r in rows if r['group'] in (1,2)]
assert all(abs(r['flat_signed_error'])<.015 for r in interior if r['b']==0)
assert any(abs(r['flat_signed_error'])>.03 for r in interior if r['b']>0)
assert all(abs(r['history_signed_error'])<.015 for r in interior)
fig,ax=axes()
for j,(key,marker) in enumerate([('flat_ruler','o'),('history_ruler','s')]):
    ax.scatter([r['emission_distance'] for r in interior],[r[key] for r in interior],marker=marker,
               label=['Flat calibration','Expansion-aware inversion'][j],s=43)
ax.plot([0,.58],[0,.58],'--',color='gray',label='Correct emission distance')
finish(fig,ax,'Overlapping event intervals as a spatial ruler','Independent emission-slice distance [length]','Inferred distance [length]')
