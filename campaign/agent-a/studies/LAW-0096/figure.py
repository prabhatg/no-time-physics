import numpy as np,json,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
mpl.rcParams.update({'svg.hashsalt':'LAW-0096','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b9c8cd','text.color':'#132f46','ytick.color':'#345062','xtick.color':'#345062','axes.labelcolor':'#345062','axes.titleweight':'bold','svg.fonttype':'none'})
t,g,h,p,q=np.loadtxt('visits.csv',delimiter=',',skiprows=1).T
fig,(a,b)=plt.subplots(2,1,figsize=(10.8,6.1),sharex=True)
fig.subplots_adjust(left=.085,right=.955,top=.77,bottom=.145,hspace=.37)
C=['#006e69','#ad471a','#163c62']
fig.text(.05,.916,'The same reference position selects two different records',fontsize=17,weight='bold')
fig.text(.05,.86,'Closed ring with a joint phase change   /   Simulated probabilities at 231 observation points',fontsize=11)
for ax in [a,b]:
    ax.grid(axis='y',color='#dde4e7',lw=.7)
    ax.set_axisbelow(True)
    ax.set_ylim(0,1.05);ax.set_xlim(0,460)
    ax.yaxis.set_major_formatter(PercentFormatter(1,0))
    ax.set_yticks([0,.5,1])
    ax.axvline(160,color='#8497a7',ls='--',lw=1)
    ax.tick_params(length=0,pad=6)
a.fill_between(t,g,color=C[1],alpha=.2)
a.plot(t,g,lw=2,color=C[1],label='First reference in position')
a.plot(t,h,lw=2.3,color=C[0],label='Both references in position')
a.legend(frameon=False,loc='center',bbox_to_anchor=(.55,.62))
a.set_title('Which samples qualify?',loc='left',pad=8)
b.plot(t,p,color=C[2],lw=2,label='Both flags set')
b.plot(t,q,color=C[0],lw=2.5,label='Both flags set and both outputs zero')
b.set_title('What do the two memories contain?',loc='left',pad=8)
b.legend(frameon=False,loc='center',bbox_to_anchor=(.595,.60))
b.set_xlabel('Simulation coordinate    ·    dashed line marks the end of the short sampling window',labelpad=10)
fig.text(.05,.028,'With one reference, the average joint return among qualifying samples falls from 22.01% on the first visit to 6.06% on the second.',fontsize=9)
fig.savefig('visits.svg',metadata={'Date':None})
from pathlib import Path
p=Path('visits.svg')
p.write_text(''.join(s.rstrip()+'\n' for s in p.read_text().splitlines()))
