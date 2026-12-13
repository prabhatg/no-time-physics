import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import csv, numpy as np
def load(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def vals(data,key):return np.array([float(x[key]) for x in data])
data=load('sweep')
case=load('audit')[-2:]
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.6),layout='constrained',gridspec_kw={'width_ratios':[1.13,1]})
colors=['#006c76','#ad412b']
for key,c,marker,label in zip(['primary','rival'],colors,['o','s'],['Common phase 0','Common phase π']):
    a.plot(vals(data,'t'),vals(data,key),marker=marker,color=c,lw=2.3,ms=5,label=label)
a.set(xlim=(.05,1.05),ylim=(.498,.545),xlabel='Exchange probability on the coupled mode',
      ylabel='Correct among completed forecasts',yticks=np.arange(.5,.541,.01))
a.legend(frameon=False,loc='upper right')
a.set_title('A   Opposite trends at fixed temperature',loc='left',weight='bold')
a.text(.07,.524,'67.5% finish after launch\nwith unlimited inputs',color='#475766',fontsize=10)
base=vals(case,'accuracy')
x=np.array([0.,1.])
b.bar(x,base,color=colors,width=.58)
for i,val in enumerate(base):b.text(i,val+.024,f'{val:.2%}',ha='center',color=colors[i],weight='bold',fontsize=12)
b.set(xticks=x,xticklabels=['Same phase\n(+π/2, +π/2)','Opposite phases\n(+π/2, −π/2)'],ylim=(0,1.05),xlim=(-.6,1.6))
b.axhline(.5,color='#424c57',ls='--',lw=1)
b.set_title('B   Identical emission, different forecasts',loc='left',weight='bold')
b.set_xlabel('Phase on the uncoupled mode by signal path')
for ax in [a,b]:
    ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(PercentFormatter(1,0))
    ax.spines[['right','top']].set_visible(False)
fig.savefig('transfer.png',dpi=135)
