import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from returns import ring
import csv
ink='#12334d';teal='#087b72';red='#b74824';blue='#3854aa';grey='#dbe4eb'
fig,(a,b)=plt.subplots(1,2,figsize=(12.6,4.7),layout='constrained',gridspec_kw={'width_ratios':[1.45,1]})
for ax in [a,b]:
    ax.grid(axis='y',c=grey,lw=.9);ax.set_axisbelow(True)
    ax.spines[['top','right','left']].set_visible(False); ax.tick_params(length=0,pad=7,colors=ink)
h,s=ring(8)
for phase,col,tag in [(64,red,'Next low'),(136,teal,'Next high')]:
    z=np.array([h[(phase+j)%len(h)]-5/8 for j in range(-64,64)])
    ix=np.arange(-64,65)
    y=np.r_[0,z.cumsum()]
    a.plot(ix[:65],y[:65],color=ink,lw=1.6)
    a.plot(ix[64:],y[64:],color=col,lw=1.7,label=tag)
    a.text(66,y[-1],str(int(40+y[-1])),color=col,va='center',fontweight='bold')
a.axvline(0,color=ink,ls='--',lw=1)
a.set(xlim=(-64,73),ylim=(-1.65,1.9),xticks=[-64,-48,-32,-16,0,16,32,48,64],ylabel='Cumulative high count minus 5/8 per event',xlabel='Return number relative to the forecast')
a.text(-32,1.55,'Identical records',ha='center',color=ink)
a.text(33,1.55,'Different futures',ha='center',color=ink)
a.set_title('A.   Two positions in the same cycle',loc='left',color=ink,fontweight='bold',pad=14)
a.legend(frameon=False,loc='lower left')
data=list(csv.DictReader(open('quantum.csv')))
for start,dx,col in [(0,-.165,red),(15,.165,teal)]:
    rows=[x for x in data if int(x['start'])==start and int(x['N'])==64]
    for k in [39,40,41]:
        val=sum(float(x['decimal']) for x in rows if int(x['count'])==k)
        b.bar(k+dx,val,width=.29,color=col,label='Stock '+str(start) if k==39 else None)
        if val:b.text(k+dx,val+.023,f'{val:.1%}',ha='center',color=col,fontsize=10)
b.set(xlim=(38.45,41.55),ylim=(0,1.03),xticks=[39,40,41],xlabel='High events in 64 completed returns',ylabel='Probability')
b.legend(frameon=False,loc='upper left',ncol=2)
b.set_title('B.   Monitored quantum source',loc='left',color=ink,fontweight='bold',pad=14)
fig.savefig('comparison.png',dpi=130,bbox_inches='tight',pad_inches=.16,metadata={'Software':'LAW-0132'})
