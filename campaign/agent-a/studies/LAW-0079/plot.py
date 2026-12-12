import sys
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
root=Path(sys.argv[1])
c=np.loadtxt(root/'channels.csv',delimiter=',')
r=np.load(root/'reference.npz')['clocks']
r=r/abs(r)
mpl.rcParams.update({'svg.hashsalt':'LAW0079','svg.fonttype':'none','font.size':10,
    'text.color':'#162f42','axes.labelcolor':'#162f42','xtick.color':'#162f42','ytick.color':'#162f42'})
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.1),layout='constrained')
for p in (a,b):
    p.spines[['top','right']].set_visible(False)
    p.grid(axis='x',color='#e1e8ea')
    p.set_axisbelow(True)
d=abs(r[:96:4,2]-r[1:96:4,2]).reshape(6,4)[:,0]
y=np.arange(6)[::-1]
a.hlines(y,0,d,color='#a54820',lw=2)
a.scatter(d,y,color='#a54820',s=37,label='B separation')
a.scatter(np.zeros(6),y,s=30,color='#02776d',label='A separation')
a.set(yticks=y,yticklabels=[f'1/{i} + 1/{j}' for i in [8,5,3] for j in [7,4]],
      xlabel='Distance between matched unit phasors',ylim=(-1.25,5.6),xlim=(-.01,.32))
a.set_title('Same charge and A, different B',loc='left',fontweight='bold')
a.legend(loc='lower left',frameon=False,ncol=2,fontsize=9)
b.hlines(np.arange(20),c[:,3],c[:,4],color='#7c949e',lw=2,label='Two-flag interval')
b.scatter(c[:,6],np.arange(20),color='#176193',s=23,label='Direct calculation')
b.scatter(c[-2:,6],[18,19],s=40,color='#a54820',zorder=3)
b.set(xlim=(-.04,1.04),yticks=[0,4,9,14,19],yticklabels=['1','5','10','15','20'],
      ylabel='Channel',xlabel='Entanglement infidelity',ylim=(-4,20.3))
b.legend(loc='lower left',frameon=False,ncol=2,fontsize=9)
b.set_title('Two coherent order tests bound the loss',loc='left',fontweight='bold')
fig.savefig(sys.argv[2],metadata={'Date':None})
p=Path(sys.argv[2])
p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
