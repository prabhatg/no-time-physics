import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator
import numpy as np
import csv
ink='#163449';red='#b84a22';blue='#315ba8';teal='#087b72'
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.1),layout='constrained')
for ax in (a,b):
    ax.grid(axis='y',color='#d3e3ec');ax.set_axisbelow(True)
    ax.spines[['top','right','left']].set_visible(False)
    ax.tick_params(colors=ink,length=0,pad=7)
# Field-dependent coefficients in the same fermion unit.
r=np.linspace(.81,2.5,220)
for val,col,name in [((8+7*r**-4)/45,teal,'Photon y'),((14+r**-4)/45,blue,'Photon z'),(0*r,red,'Normal scalar')]:
    a.plot(r,val,color=col,lw=2.4,label=name)
a.axvline(1,ls=':',lw=1,color=ink)
a.scatter(1,1/3,color=ink,zorder=5,s=32)
a.text(1.08,.393,'Both photons at 1/3',fontsize=10,color=ink)
a.set(xlabel='Scalar partner mass / fermion mass',ylabel='Leading index shift / (α² B² / m_f⁴)',ylim=(-.03,.59),xlim=(.8,2.5))
a.legend(frameon=False,ncol=3,loc='upper right',fontsize=9,columnspacing=.9)
a.set_title('A.   Equal photon shifts leave a scalar gap',color=ink,loc='left',fontweight='bold',pad=12)
with open('drift.csv') as f:
    rows=list(csv.DictReader(f))
for j,col in [(1,teal),(2,blue)]:
    for n in [32,64]:
        item=next(t for t in rows if int(t['j'])==j and int(t['n'])==n)
        lo,hi=map(float,[item['readout_low'],item['readout_high']])
        row=(2-j)*3+(n==32)
        b.plot([lo,hi],[row,row],color=col,lw=7,solid_capstyle='round')
        b.text(hi+.02 if j==1 else lo-.02,row,f'{lo:.3f} – {hi:.3f}',ha='left' if j==1 else 'right',va='center',color=col)
b.axvline(.3,color=ink,ls=':',lw=1)
b.set(yticks=[4,3,1,0],yticklabels=['One ripple, n = 32','n = 64','Two ripples, n = 32','n = 64'],xlim=(0,.60),ylim=(-.6,4.6),xlabel='Excess cycles including the ±1/32 error budget')
b.set_title('B.   Same field histogram, different counts',color=ink,loc='left',fontweight='bold',pad=12)
fig.savefig('comparison.png',dpi=118,bbox_inches='tight',pad_inches=.16,metadata={'Software':'LAW-0135'})
