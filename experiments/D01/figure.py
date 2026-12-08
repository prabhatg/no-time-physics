import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

with open('summary.csv') as stream: rows=list(csv.DictReader(stream))
with open('enclosures.csv') as stream: enclosures=list(csv.DictReader(stream))
fig,ax=plt.subplots(1,2,figsize=(8.6,3.3),layout='constrained')
colors=('#28598d','#ac451f')
for kind,label,c in zip(('timelike','spacelike'),('Time','Space'),colors):
    xs=[256,1024,4096]
    xx=[100*np.array([float(r['relative_rmse']) for r in rows if r['type']==kind and int(r['density'])==d]) for d in xs]
    ax[0].plot(xs,[np.mean(x) for x in xx],color=c,label=label,marker='o')
    ax[0].fill_between(xs,[min(x) for x in xx],[max(x) for x in xx],alpha=.14,color=c)
ax[0].set(xscale='log',xlabel='Expected reference event count',ylabel='Relative RMSE (%)',title='Held-out interval reconstruction',xticks=xs,xticklabels=[str(x) for x in xs])
ax[0].minorticks_off();ax[0].legend(frameon=False)
for idx,(key,label,c) in enumerate([('enclosure','Minimal enclosure','#737782'),('exclusive','Exclusive-region counts',colors[1])]):
    vals=[]
    for s in (.22,.36,.48):
        selected=[float(r[key])/s-1 for r in enclosures if int(r['density'])==4096 and float(r['target'])==s]
        vals.append(100*np.mean(selected))
    ax[1].bar(np.arange(3)+.16*(2*idx-1),vals,width=.31,color=c,label=label)
ax[1].set(xlabel='Spatial separation / reference interval',ylabel='Mean relative error (%)',title='Same 24 high-density graphs',xticks=range(3),xticklabels=['.22','.36','.48'])
ax[1].legend(frameon=False,fontsize=8)
for a in ax:
    a.spines[['top','right']].set_visible(False);a.grid(axis='y',alpha=.16)
fig.savefig('D01_joint_intervals.png',dpi=180)
