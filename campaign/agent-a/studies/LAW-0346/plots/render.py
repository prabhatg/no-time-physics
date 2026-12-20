"""Run from the study directory after the replay. Optional matplotlib 3.10.8."""
from pathlib import Path
import matplotlib as mpl, numpy as np,json
mpl.use("Agg")
import matplotlib.pyplot as plt
navy,teal,rust='#173850','#00796e','#b44125'
mpl.rcParams.update({'svg.hashsalt':'346','font.size':10,'text.color': navy,'axes.labelcolor':navy,'axes.edgecolor':'#adbcc8','axes.spines.top':False,'axes.spines.right':False,'xtick.color':navy,'ytick.color':navy})
f,(a,b,c)=plt.subplots(1,3,figsize=(14,5))
f.subplots_adjust(left=.07,right=.98,bottom=.21,top=.72,wspace=.34)
f.text(.052,.90,'Gravity depends on how the region grows',fontsize=19,weight='bold')
f.text(.052,.813,'LAW-0346     /     The temporal coefficient converges. The trace response keeps growing. Extending the future changes the action derivative.',fontsize=10.7)
for ax,t in zip((a,b,c),['Flat tensor coefficient','Flat trace at separation 3.2 k','de Sitter volume derivative']):
    ax.set_title(t,loc='left',weight='bold',pad=14,fontsize=12)
    ax.grid(axis='y',alpha=.19)
x,y,z=np.loadtxt('tensor.log',skiprows=7,usecols=(0,1,2)).T
a.axhline(1,color=navy,lw=1,ls=':')
a.plot(x,y,'o-',color=teal,label='Sharp window')
a.plot(x,z,'s--',color=rust,label='Slab average')
a.set_xscale('log',base=2)
a.set_xticks(x,[str(int(p)) for p in x])
a.set_xlabel('Depth in units of k')
a.set_ylabel('Ratio to Einstein coefficient')
a.legend(loc='lower right',frameon=False,fontsize=9)
w=json.loads(Path('trace.log').read_text().splitlines()[1])
b.plot([3,4,5,8,16,32,64],np.array(w[-1])*1e6,'o-',color=rust)
b.set_xlabel('Pair duration cutoff in units of k')
b.set_ylabel('Mixed derivative × 10⁶')
b.text(.07,.84,'Positive slope survives\ncutoff doubling',transform=b.transAxes,fontsize=10)
m,F,D=np.loadtxt('insert.log',skiprows=1,usecols=(0,1,6)).T
for v,color in [(.1,teal),(.3,rust)]:
    mask=(m==v)&(F<=5)
    c.plot(F[mask],D[mask],'o-',label='m/H = '+str(v),color=color)
c.set_yscale('symlog',linthresh=1)
c.axhline(0,color=navy,lw=1,ls=':')
c.set_ylim(-2000,1.5)
c.set_xlabel('Future boundary in e-folds')
c.set_ylabel('Derivative per unit volume')
c.legend(loc='lower left',frameon=False,fontsize=9)
f.text(.052,.036,'All curves connect calculations. The last panel fixes the past at 30 e-folds and uses a signed log scale outside [−1, 1]. These are model responses.',fontsize=9)
f.savefig('results.svg',metadata={'Date':None})
