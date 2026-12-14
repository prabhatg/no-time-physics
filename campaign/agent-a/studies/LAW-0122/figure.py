from lead import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
    'axes.spines.left':False,'axes.spines.bottom':False,'xtick.major.size':0,'ytick.major.size':0,
    'text.color':'#132e48','axes.labelcolor':'#132e48','xtick.color':'#375770','ytick.color':'#375770'})
def data(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
fig,(a,b)=plt.subplots(2,1,figsize=(9.4,6.1))
fig.subplots_adjust(left=.24,right=.95,bottom=.105,top=.875,hspace=.68)
fig.text(.035,.943,'A forecast can survive while the chance to check it changes',fontsize=16,weight='bold')
rows=[x for x in data('attacks') if x['N']=='4' and x['pad']=='0']
s=np.zeros(3)
for col,label,color in [('full','Completed','#087e79'),('revoked','Revoked','#486384'),('pending','Unresolved','#f5ae4f')]:
    values=np.array([float(x[col]) for x in rows])
    a.barh([2,1,0],values,left=s,color=color,label=label,height=.64)
    for y,l,v in zip([2,1,0],s,values):
        a.text(l+v/2 if v>.06 else 1.01,y,f'{100*v:.1f}%',va='center',ha='center' if v>.06 else 'left',
              fontsize=9,color='#152e42' if col=='pending' else 'white')
    s+=values
a.set(yticks=[2,1,0],yticklabels=['Sign only','Sign + one site','Sign + all positions'],xlim=(0,1.01),xticks=[])
a.set_title('Outcomes per preparation by information leaked to the detector bath',loc='left',weight='bold',fontsize=11)
a.legend(ncol=3,loc='upper center',bbox_to_anchor=(.5,-.01),frameon=False)
w={x['test']:100*float(x['agreement']) for x in data('witnesses')}
b.axvline(50,alpha=.45,zorder=0,color='#9c4b20',ls='--',lw=1)
for y,lo,hi in [(2,'fairlowerWitness','fairupperWitness'),(1,'pair_min','pair_max'),(0,'biasedlowerWitness','biasedupperWitness')]:
    l,h=w[lo],w[hi]
    b.plot([l,h],[y,y],lw=4,marker='o',color='#087e79')
    for x,dx,align in [(l,-2,'right'),(h,2,'left')]:b.text(x+dx,y,f'{x:.1f}%',va='center',ha=align,bbox=dict(facecolor='white',edgecolor='none',pad=.5))
    if y!=2:b.plot(w['pair_not_markov'],y,'D',color='#132e48',ms=7)
b.set(yticks=[2,1,0],yticklabels=['Fair triples','Neighbor pairs, ρ = 0.6','Chain triples, ρ = 0.6'],xlim=(0,100),ylim=(-.5,2.5))
b.xaxis.set_major_formatter(PercentFormatter(100))
b.set_title('Allowed agreement among completed forecasts by tag calibration',loc='left',weight='bold',fontsize=11)
fig.text(.035,.02,'Four particles, γ = 1. Diamonds mark the Markov prediction. The dashed line marks chance.',fontsize=10)
fig.savefig('forecast.png',dpi=150)
