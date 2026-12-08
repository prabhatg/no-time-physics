import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

rows=list(csv.DictReader(open('arrivals.csv')))
fig,axes=plt.subplots(1,2,figsize=(8.4,3.25),layout='constrained',sharey=True)
for ax,k,title in zip(axes,('light','matter'),('Photon echo clock','Massive shuttle clock')):
    x=np.arange(len(rows))
    ax.bar(x-.16,[int(r['home_'+k]) for r in rows],width=.31,label='Home',color='#255d81')
    ax.bar(x+.16,[int(r['mobile_'+k]) for r in rows],width=.31,label='Traveler',color='#b4562d')
    if k=='matter':ax.scatter(x+.16,[int(r['alt_mobile_matter']) for r in rows],marker='x',s=49,lw=2,color='#392c46',label='Alternative dispersion')
    ax.set(xlabel='Route',xticks=x,xticklabels=[r['route'] for r in rows],title=title,ylim=(0,16));ax.legend(frameon=False,fontsize=8)
    ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',alpha=.14)
axes[0].set_ylabel('Completed base returns at reunion')
fig.savefig('G90_home_and_traveler.png',dpi=175)
