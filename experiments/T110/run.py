"""No-read, capture and clock-miss probabilities at a physical first passage."""
from irregular import schedule,H,B
from meter import p,cdf,deadline,reference,convolution,mean_rival,mean_trigger
from output import save_table,axes,finish
rows=[];dists=[]
for prep,seed,d,g in schedule():
    paths=g.lengths()
    for port,dist in paths.items():
        for k,w in sorted(dist.items()):
            dists.append(dict(preparation=prep,seed=seed,depth=d,port=port,links=k,weight=w))
    held=reference(g,0.).sum(axis=0).real*p
    pred=[convolution(paths,port,0.)[0].sum().real*p for port in (H,B)]
    trig=cdf(deadline)
    rival=[mean_rival(paths,port) for port in (H,B)]
    rows.append(dict(preparation=prep,seed=seed,depth=d,vertices=len(g.nodes),links=len(g.edges),
                     home=held[0],bypass=held[1],trigger_miss=trig-sum(held),timeout=1-trig,
                     forecast_home=pred[0],forecast_bypass=pred[1],forecast_miss=trig-sum(pred),
                     forecast_timeout=1-trig,mean_trigger=mean_trigger,rival_home=rival[0],rival_bypass=rival[1],
                     max_forecast_error=max(abs(pred[0]-held[0]),abs(pred[1]-held[1]),abs(sum(held)-sum(pred))),
                     max_mean_rival_error=max(abs(rival[0]-held[0]),abs(rival[1]-held[1]))))
save_table('observations.csv',rows);save_table('path_weights.csv',dists)
assert all(abs(sum(r[k] for k in ('home','bypass','trigger_miss','timeout'))-1)<1e-9 and r['max_forecast_error']<1e-9 for r in rows)
fig,ax=axes()
for d in (1,2):
 ss=[r for r in rows if r['depth']==d]
 ax.plot([r['seed'] for r in ss],[r['home'] for r in ss],'o-',label=f'Home, depth {d}')
 ax.plot([r['seed'] for r in ss],[r['bypass'] for r in ss],'x--',label=f'Bypass, depth {d}')
finish(fig,ax,'One stopping instrument across six generated graphs','Seed of local production marks','Capture probability per launch')
