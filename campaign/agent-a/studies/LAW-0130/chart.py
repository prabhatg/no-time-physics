import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import csv
from fractions import Fraction
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.7),layout='constrained',gridspec_kw={'width_ratios':[1,1.12]})
ink='#16334c';teal='#087b77';red='#bd4929';grey='#cdd9e2'
for ax in (a,b):
    ax.spines[['left','right','top']].set_visible(False)
    ax.grid(axis='x',color=grey);ax.set_axisbelow(True);ax.tick_params(length=0,pad=6,colors=ink)
a.set_title('A.  Force reversal tests speed equality',loc='left',fontweight='bold',fontsize=13,color=ink,pad=18)
rows=list(csv.DictReader(open('force.csv')))
for c,label,col,m in [('16/25','0.64',red,'o'),('1','1.00',ink,'s'),('34/25','1.36',teal,'^')]:
    group=[r for r in rows if r['speed_squared']==c]
    a.plot([float(r['lambda']) for r in group],[float(r['Xddot']) for r in group],marker=m,color=col,lw=2,ms=7,label=label)
a.set_xticks(range(-2,3));a.set_ylim(-.065,.065)
a.set_ylabel('Energy centroid acceleration',color=ink)
a.set_xlabel('Signed transverse field amplitude',color=ink,labelpad=9)
a.legend(title='Matter speed²',frameon=False,ncol=3,fontsize=9,loc='lower center',bbox_to_anchor=(.5,-.40))
b.set_title('B.  The detector can reverse the forecast',loc='left',fontweight='bold',fontsize=13,color=ink,pad=18)
rows=list(csv.DictReader(open('meter.csv')))
b.axvline(0,c=ink,lw=1.4)
for i,(rule,label) in enumerate([('front','Leading edge'),('fixed','Fixed energy'),('half','Half of pulse'),('full','Full pulse')]):
    row,=[r for r in rows if r['rule']==rule and r['heavy_width']=='5' and r['k']=='2' and r['relative_error']=='0' and r['common']=='0' and r['port_bias']=='none']
    val=[float(Fraction(row[key])) for key in ['min_lead','max_lead']]
    b.plot(val,[i,i],color=grey,lw=2.5)
    b.scatter(val,[i,i],s=90,c=[teal if x>0 else red for x in val],zorder=3)
    b.text(3.35,i,row['win']+'/4',va='center',color=ink,fontweight='bold')
b.set_yticks(range(4),['Leading edge','Fixed energy','Half of pulse','Full pulse'])
b.set_ylim(3.5,-.5);b.set_xlim(-3.1,4.05);b.set_xticks(range(-3,4))
b.set_xlabel('Lead of the higher-energy pulse',color=ink,labelpad=9)
b.text(.0,-.27,'Later',color=red,transform=b.transAxes,fontweight='bold')
b.text(.5,-.27,'Earlier',color=teal,transform=b.transAxes,fontweight='bold')
b.text(.9,-.27,'Wins',color=ink,transform=b.transAxes,fontweight='bold')
fig.savefig('comparison.png',dpi=125,bbox_inches='tight',pad_inches=.17,metadata={'Software':'LAW-0130'})
