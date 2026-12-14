from pathlib import Path
import sys
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'svg.hashsalt':'LAW0078','svg.fonttype':'none','font.size':10,
    'text.color':'#163147','axes.labelcolor':'#163147','xtick.color':'#163147','ytick.color':'#163147'})
root=Path(sys.argv[1])
clocks=np.loadtxt(root/'clocks.csv',delimiter=',')
bank=np.loadtxt('bank.txt')
pred=np.load(root/'forecasts.npz')['transfer'][:,1,:]
actual=np.load(root/'reference.npz')['values'].reshape(36,2,3,-1)[:,1,2,1:3]
def unit(x):
    z=x[:,0]+1j*x[:,1]
    return z/abs(z)
phase_distance=abs(unit(pred)-unit(actual))
fig,(a,b)=plt.subplots(1,2,figsize=(10.5,3.9),layout='constrained')
for ax in [a,b]:
    ax.spines[['top','right']].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dce6eb')
a.set_title('Clock transfer across 36 histories',loc='left',fontweight='bold',pad=12)
a.scatter(np.arange(1,37),clocks[:,2],s=17,color='#b34728',label='Double the final phase')
a.scatter(np.arange(1,37),phase_distance,s=13,color='#087569',label='Local records')
a.axhline(.002,color='#b34728',ls='--',lw=1)
a.set(ylim=(-.013,.31),xlim=(0,37),xlabel='History in registration order',ylabel='Clock B unit-phasor error')
a.legend(frameon=False,loc='upper left',fontsize=9)
b.set_title('Closed absorption with two output levels',loc='left',fontweight='bold',pad=12)
b.bar(bank[:,0],100*bank[:,5],width=1.1,color='#296184')
b.set(xticks=bank[:,0],ylim=(0,54),xlabel='Strip width in faces',ylabel='Maximum absorption (%)')
for w,count,_,_,_,v,*_ in bank:
    b.text(w,100*v+1,f'{100*v:.1f}%',ha='center',weight='bold')
    b.text(w,4,f'{int(count)} levels\nfor 100%',ha='center',color='white',fontsize=9)
fig.savefig(sys.argv[2],metadata={'Date':None})
p=Path(sys.argv[2])
p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
