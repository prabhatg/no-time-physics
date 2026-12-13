import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import csv
ink='#153750';green='#04796c';rust='#bd4b24';blue='#4657ad';grey='#d8e3eb'
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,4.4),layout='constrained')
for ax in (a,b):
    ax.set_axisbelow(True);ax.grid(axis='y',color=grey)
    ax.spines[['top','right','left']].set_visible(False)
    ax.tick_params(length=0,pad=7,colors=ink)
ticks=np.arange(1057)
for i,c,name in [(1,rust,'y, fundamental'),(2,blue,'y, second mode'),(0,green,'z, either mode')]:
    slope=0 if not i else i*(np.sqrt(1+(130/(4224*i))**2)-1)
    a.plot(ticks,ticks*slope,color=c,lw=2.6,label=name)
    if i:a.errorbar([1056],[1056*slope],yerr=1/32,fmt='o',c=c,capsize=4)
a.set(xlim=(0,1100),ylim=(-.04,.56),xticks=[0,264,528,792,1056],xlabel='Completed scalar cycles',ylabel='Extra gauge cycles')
a.legend(loc='upper left',frameon=False)
a.set_title('A.   One local cone, unequal clock rates',loc='left',fontweight='bold',color=ink,pad=13)
v=np.linspace(0,1,201)
b.plot(v,v*0+1,c=green,lw=2.6,label='Born–Infeld')
b.plot(v,(1+3*v/(4*np.sqrt(1+v)))**(-.5),c=rust,lw=2.6,label='Quartic rival')
with open('uniform.csv') as f:
    for row in csv.DictReader(f):
        if row['mode']=='1' and row['pinning']=='matched' and row['wall']=='optical' and row['law']=='quartic':
            b.scatter(float(row['u']),float(row['split_z_y']),s=42,c=rust,zorder=4,edgecolors='white')
b.set(xlim=(-.025,1.025),ylim=(.785,1.024),xlabel='Uniform magnetic bias  B²/T',ylabel='Frequency ratio, z over y')
b.legend(loc='upper right',frameon=False,bbox_to_anchor=(1,.89))
b.set_title('B.   Equal magnetic energy, different spectra',loc='left',fontweight='bold',color=ink,pad=13)
fig.savefig('comparison.png',dpi=115,bbox_inches='tight',pad_inches=.15,metadata={'Software':'LAW-0134'})
