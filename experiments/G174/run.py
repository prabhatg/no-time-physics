"""Propagate signed matter-source perturbations, preserving both exit records."""
from collections import defaultdict
import numpy as np
from irregular import specimen,A,C,H,B
from output import save_table,axes,finish

def flux(g,q):
    weights={A:q,C:-q}
    result=[]
    while weights:
        home=weights.pop(H,0.);bypass=weights.pop(B,0.)
        result.append((home,bypass,sum(weights.values())))
        new=defaultdict(float)
        for u,w in weights.items():
            for v in g.out[u]:
                new[v]+=w/len(g.out[u])
        weights=new
    return result
rows=[];bins=[]
for seed,d in [(0,0)]+[(s,n) for s in (17,41,73) for n in (1,2)]:
  curves={}
  for orient in ('H-B','B-H'):
    g=specimen(seed,d,orient)
    roles=[g.lengths(A),g.lengths(C)]
    for q in (-1.,0.,1.):
      results=flux(g,q)
      total_H=total_B=0.
      e=0.;res=0.;active=[]
      for j,(a,b,inside) in enumerate(results):
        total_H+=a;total_B+=b
        forecast=[q*(roles[0][p].get(j,0)-roles[1][p].get(j,0)) for p in (H,B)]
        e=max(e,abs(a-forecast[0]),abs(b-forecast[1]))
        res=max(res,abs(total_H+total_B+inside))
        if abs(a)+abs(b)>1e-13:active.append(j)
        bins.append(dict(seed=seed,depth=d,orientation=orient,q=q,step=j,home_flux=a,bypass_flux=b,
                         in_flight_charge=inside,cumulative_outflow=total_H+total_B))
      if q==1:curves[orient]=[r[0] for r in results]
      rows.append(dict(seed=seed,depth=d,orientation=orient,q=q,home_charge=total_H,bypass_charge=total_B,
                       first_arrival=min(active,default=-1),max_charge_residual=res,
                       max_forecast_error=e,instantaneous_precursor_error=abs(total_H) if q else 0.))
  a,b=(np.array(curves[x]) for x in ('H-B','B-H'))
  diff=np.pad(a,(0,max(0,len(b)-len(a))))-np.pad(b,(0,max(0,len(a)-len(b))))
  ix=np.where(abs(diff)>1e-13)[0]
  for r in rows[-6:]:
    r['earliest_orientation_difference']=int(ix[0]) if ix.size else -1
    r['integrated_H_flux_orientation_difference']=r['q']*float(sum(diff))
save_table('observations.csv',rows);save_table('impulses.csv',bins)
assert all(r['max_charge_residual']<1e-10 and r['max_forecast_error']<1e-10 for r in rows)
fig,ax=axes()
for orient in ('H-B','B-H'):
 rr=[r for r in bins if r['seed']==41 and r['depth']==2 and r['q']==1 and r['orientation']==orient]
 ax.plot([r['step'] for r in rr],[r['home_flux'] for r in rr],'.-',label=orient)
finish(fig,ax,'The conserved source reaches the detector through different event chains','Propagation layer [links]','Signed home flux per dipole')
