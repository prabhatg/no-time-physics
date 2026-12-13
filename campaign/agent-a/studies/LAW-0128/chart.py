import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import csv
import numpy as np
from fractions import Fraction
with open('transfer.csv') as f:rows=list(csv.DictReader(f))
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.8),layout='constrained')
ink='#1c344c';palette=['#146b83','#bf582b','#736491']
for a in [ax,bx]:
    a.spines[['right','top']].set_visible(False)
    a.tick_params(length=0,pad=6,colors=ink)
    a.set_axisbelow(True);a.grid(axis='y',color='#e2e7eb')
x=np.arange(3)
for j,name in enumerate(['Quadratic','Nonlinear','Cyclic (5)']):
    y=[float(Fraction(t['calibratedRatio'])) for t in rows[4*j:4*j+3]]
    bars=ax.bar(x+(j-1)*.25,y,width=.23,color=palette[j],label=name)
    ax.bar_label(bars,padding=3,color=ink)
ax.set(xticks=x,xticklabels=['First','Second','Third'],ylabel='Work / first increment',ylim=(0,23))
ax.legend(frameon=False,loc='upper left')
ax.set_title('Work to add one unit of flux',loc='left',color=ink,weight='bold')
for j,name in enumerate(['Quadratic','Nonlinear','Cyclic (5)']):
    y=float(rows[4*j+1]['transport'])
    bx.vlines(j,1e-11,y,color=palette[j],lw=5)
    bx.scatter(j,y,color=palette[j],s=75)
    bx.annotate('28.23%' if j==1 else '1.74 × 10⁻¹⁰',(j,y),xytext=(0,10),textcoords='offset points',ha='center',color=ink)
bx.set_yscale('log')
bx.set(xticks=x,xticklabels=['Quadratic','Nonlinear','Cyclic (5)'],ylim=(1e-11,5),xlim=(-.5,2.5),ylabel='Dephased probability (log scale)')
bx.set_title('Valid two-unit reading at eight links',loc='left',color=ink,weight='bold')
fig.suptitle('One calibration leaves three different field laws in play',fontsize=15,weight='bold',color=ink)
fig.savefig('comparison.png',dpi=150)
