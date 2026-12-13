import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import csv
from matplotlib.ticker import PercentFormatter
ink='#12334d';teal='#087b72';red='#b74824';blue='#3854aa';grey='#dbe4eb'
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.3),layout='constrained',gridspec_kw={'width_ratios':[1,1.55]})
for ax in [a,b]:
    ax.grid(axis='y',c=grey,lw=.9);ax.set_axisbelow(True)
    ax.spines[['top','right','left']].set_visible(False); ax.tick_params(length=0,pad=7,colors=ink)
    ax.yaxis.set_major_formatter(PercentFormatter(1,0))
    ax.set_ylim(0,1.08)
with open('words.csv') as f:
    words=list(csv.DictReader(f))
vals=[]
for n in [1,2,3]:
    sel=[r for r in words if len(r['signs'])==n]
    vals.append(sum(int(r['ways']) for r in sel if r['certain']!='None')/int(sel[0]['total']))
    vals.append(sum(max(int(r['next_low']),int(r['next_high'])) for r in sel)/int(sel[0]['total']))
for i,c in enumerate([teal,blue]):
    bars=a.bar(np.arange(3)+(i-.5)*.34,vals[i::2],width=.32,color=c,label=['Certain coverage','Best accuracy'][i])
    a.bar_label(bars,labels=[f'{v:.1%}' for v in vals[i::2]],padding=4,fontsize=9)
a.set_xticks(range(3),[1,2,3])
a.legend(frameon=False,ncol=2,loc='upper center',fontsize=9)
a.set_xlabel('Previous signs available')
a.set_title('A.   Coverage and best accuracy',loc='left',color=ink,fontweight='bold',pad=12)
with open('support64.csv') as f:
    data=list(csv.DictReader(f))
for i,(delta,c,name) in enumerate([('1/128',teal,'Weak noise'),('-',blue,'Independent'),('127/128',red,'Strong noise')]):
    rows=[r for r in data if r['epsilon']=='1/2' and r['delta']==delta and r['m'] in ['8','-'] and r['process']!='after_low']
    x=np.array([int(r['K']) for r in rows])
    y=np.array([int(r['mass'])/int(r['total']) for r in rows])
    assert len(x)==17 and abs(y.sum()-1)<1e-12
    b.bar(x+(i-1)*.26,y,width=.245,color=c,label=name)
    b.text(40+(i-1)*.26,y[8]+.025,f'{y[8]:.1%}',ha='center',bbox=dict(facecolor='white',pad=.7,edgecolor='none'),color=c,fontsize=9,fontweight='bold')
b.set(xlim=(36.45,43.55),xticks=range(37,44),xlabel='High count in 64 returns (central range shown)')
b.legend(frameon=False,loc='upper center',ncol=3,fontsize=9)
b.set_title('B.   Identical eight-contact calibration',loc='left',color=ink,fontweight='bold',pad=12)
fig.savefig('comparison.png',dpi=120,bbox_inches='tight',pad_inches=.16,metadata={'Software':'LAW-0133'})
