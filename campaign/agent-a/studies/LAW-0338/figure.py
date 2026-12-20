import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from fractions import Fraction as Q
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','svg.hashsalt':'338','text.color':'#173049','axes.labelcolor':'#173049','xtick.color':'#40576a','ytick.color':'#40576a','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#becbd2'})
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.3),gridspec_kw={'width_ratios':[1,1.38]})
fig.subplots_adjust(left=.07,right=.98,bottom=.21,top=.77,wspace=.63)
blue='#006e75';red='#b74d25';navy='#244860'
fig.text(.03,.91,'What changes the odds of an order?',fontsize=17,weight='bold')
rows=[r.split() for r in Path('diagnose.log').read_text().splitlines() if r.startswith('logR expected')]
v=np.array([r[5:9] for r in rows],float)
a.axhline(0,lw=1,c='#93a5b0')
a.errorbar(range(4),v[:,1],yerr=v[:,3],fmt='o',color=blue,capsize=5,label='Local sampling')
a.scatter(np.arange(4)+.16,v[:,0],color=red,marker='D',s=32,label='Prediction')
a.set(xticks=range(4),xticklabels=['0','1','8','32'],xlabel='Extra links per side (L)',ylim=(-.115,.11))
a.set_title('Three switches  /  log R',loc='left',weight='bold')
a.legend(frameon=False,loc='upper left',fontsize=9)
P=Path('order.log').read_text().splitlines()
i=next(i for i,r in enumerate(P) if r.startswith('pair 561'))
r=[float(Q(P[i+j].split('two ')[1].split()[0])) for j in [1,2,3,4]]
d=float(Path('singular.log').read_text().split()[-1])
c=float(Path('connected.log').read_text().splitlines()[-2].split()[-1])
x=[1.75,1,r[3],r[0],r[1],c,r[2],d]
labels=['Pinned graph','Retarded','No smearing, μ = 0','Smeared, μ = 0','μ = 1/16','μ = 1/15','μ = 1/4','μ = 1/16, damped']
b.axvline(1,c='#93a5b0',lw=1)
for j,m in enumerate(x):
    color=blue if m<1 else red if m>1 else navy
    b.plot([1,m],[j,j],c=color,lw=2);b.plot(m,j,'o',color=color)
    b.text(m+.055 if m>=1 or m<.32 else m-.055,j,f'{m:.3f}',ha='left' if m>=1 or m<.32 else 'right',va='center',fontsize=9,bbox=dict(facecolor='white',edgecolor='none',pad=.6))
b.set(yticks=range(8),yticklabels=labels,xlim=(0,2.1),ylim=(7.6,-.6),xlabel='Relative weight of 56104732 to 52607413',xticks=[0,.5,1,1.5,2])
b.tick_params(axis='y',length=0)
b.set_title('Matched pair  /  two real fields',loc='left',weight='bold')
fig.text(.03,.034,'Left   95% t intervals over four synthetic runs.     Right   Equal prior, unity means equal weight. Damping δ = 1/2.',fontsize=9)
fig.savefig('results.svg',metadata={'Date':None})
p=Path('results.svg')
p.write_text(''.join(line.rstrip()+'\n' for line in p.read_text().splitlines()))
