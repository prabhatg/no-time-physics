import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','svg.hashsalt':'342','text.color':'#132f45','axes.labelcolor':'#132f45','xtick.color':'#395467','ytick.color':'#395467','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b2c3cd'})
fig,(a,b,c)=plt.subplots(1,3,figsize=(13.8,4.85))
fig.subplots_adjust(left=.068,right=.983,bottom=.20,top=.733,wspace=.35)
fig.text(.045,.90,'Can a stable causal response carry a particle?',fontsize=18,weight='bold')
fig.text(.045,.819,'LAW-0342     /     Mean poles, noise on individual orders and a geometric control',fontsize=11)
teal='#007e78';red='#b54527';blue='#336488'
for ax in (a,b,c):
    ax.grid(axis='y',alpha=.17)
    ax.set_axisbelow(True)
for i,(ax,label) in enumerate(zip((a,b,c),['Original link growth','Pulse error on 96 orders','Reconstruction error'])):
    ax.set_title(label,loc='left',fontsize=12,weight='bold',pad=13)
v=[float(l.split()[10]) for l in Path('growth.log').read_text().splitlines() if l.startswith('mass eta')]
a.set_yscale('log')
a.scatter(['e','μ','p','W','H','top'],v,c=[teal if x<1 else red for x in v],s=54)
a.axhline(1,c=blue,ls='--')
a.set_ylabel('e-folds in 13.8 Gyr')
a.set_xlabel('Scalar proxy mass')
a.set_ylim(1e-9,1e11)
a.margins(x=.1)
q=[l.split() for l in Path('orders.log').read_text().splitlines() if 'rel biasPred' in l][-15:-10]
for i,row in enumerate(q):
    y,lo,hi=map(float,row[-7:-4])
    b.errorbar(i,y,[[y-lo],[hi-y]],fmt='o',c=[blue,teal,blue,blue,red][i],capsize=5)
b.set_xticks(range(5),[r[0] for r in q])
b.axhline(.05,c=red,ls='--')
b.set_yscale('log')
b.set_ylabel('Relative RMS with 95% interval')
b.set_xlabel('Uniform pulse, m = 3, density = 4096')
b.margins(x=.12)
v=np.array([[.317,2.64,2.63],[.293,2.88,2.76],[.316,2.56,2.28],[.285,2.60,2.37],[.302,1.97,1.62],[.340,2.84,2.27],[.296,299.52,299.35],[.310,39.08,39.07]])
c.scatter(range(8),v[:,0],s=32,c=teal,label='Duration')
c.scatter(range(8),v[:,1:].max(axis=1),s=35,c=red,marker='D',label='Worse length')
c.set_yscale('log')
c.set_ylim(.18,900)
c.axhline(5,ls='--',c=blue)
c.set_xticks(range(8),['1','2','3','4','5','6','A','B'])
c.legend(loc='upper left',frameon=False)
c.set_ylabel('Relative RMS (%)')
c.set_xlabel('Six regular cases and two adverse cases')
fig.text(.045,.034,'Dashed lines mark one e-fold and the two 5% error targets. The pulse test uses the limiting four weights T.',fontsize=9)
fig.savefig('results.svg',metadata={'Date':None})
