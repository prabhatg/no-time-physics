import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','svg.hashsalt':'341','text.color':'#132f45','axes.labelcolor':'#132f45','xtick.color':'#395467','ytick.color':'#395467','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b2c3cd'})
fig,(a,b,c)=plt.subplots(1,3,figsize=(13.3,4.9))
fig.subplots_adjust(left=.06,right=.978,bottom=.22,top=.745,wspace=.32)
fig.text(.04,.90,'What reaches a finite detector?',fontsize=18,weight='bold')
fig.text(.04,.819,'LAW-0341     /     Paired field estimates, curved geometry and conditional dark production',fontsize=11)
good='#007768';bad='#b84721';blue='#375797'
for ax in (a,b,c):
    ax.grid(axis='y',color='#e3eaee');ax.set_axisbelow(True);ax.tick_params(length=0,pad=5)
d=np.loadtxt('fields.dat')
ns=[256,1024,4096]
for k,j,col,label in [(.4,5,good,'Direct links'),(.4,7,blue,'Inverse, k/L = .4'),(.25,7,bad,'Inverse, k/L = .25')]:
    xs=[d[(d[:,0]==n)&(d[:,6]==k),j] for n in ns]
    a.semilogy(range(3),[x.std(ddof=1)/abs(x.mean()) for x in xs],'-o',color=col,label=label)
a.set(xticks=range(3),xticklabels=ns,xlabel='Density in box units',ylim=(.08,100))
a.set_title('A    Relative SD of received field',loc='left',weight='bold',fontsize=10)
a.legend(loc='upper right',frameon=False,fontsize=8)
u=np.array([line.split()[-3:-1] for line in open('ds.log') if line.startswith('held-out')][:4],float)*100
for i,(col,tag) in enumerate([(good,'Clock'),(blue,'Ruler')]):
    b.bar(np.arange(4)+.16*(2*i-1),u[:,i],.31,color=col,label=tag)
b.set(xticks=range(4),xticklabels=['I','II','III','IV'],ylim=(0,5.4),xlabel='Held-out de Sitter cases')
b.axhline(5,ls='--',c=bad)
b.set_title('B    RMS error after calibration (%)',loc='left',weight='bold',fontsize=10)
b.legend(loc='upper left',frameon=False,fontsize=8)
v=np.array([line.split()[-3] for line in open('dark.log') if line.startswith('T GeV')],float).reshape(3,2,3)
for i,(col,tag) in enumerate([(bad,'10⁻¹⁹ m'),(blue,'10⁻²² m'),(good,'10⁻²⁵ m')]):
    c.semilogy(range(3),v[i,1],'-o',color=col,label=tag)
c.axhspan(2.7,10.8,color='#b49d41',alpha=.3);c.set(xticks=range(3),xticklabels=['.01','.1','1'],xlabel='Reheating temperature (GeV)',ylim=(1e-8,1e8))
c.set_title('C    Dark to baryonic mass ratio',loc='left',weight='bold',fontsize=10)
c.legend(loc='lower right',ncol=1,frameon=False,fontsize=8,bbox_to_anchor=(1,.16))
fig.text(.04,.045,'A   Synthetic shell with a = L.       B   Independent calibration and scoring halves.       C   Supplied 100 GeV parent. Shaded band spans a factor of two around 5.4.',fontsize=9)
fig.savefig('results.svg',metadata={'Date':None})
