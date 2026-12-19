import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
navy,teal,red='#173854','#008174','#ad4325'
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','svg.hashsalt':'LAW0337',
'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,
'text.color':navy,'xtick.color':navy,'ytick.color':navy,'axes.labelcolor':navy})
fig,ax=plt.subplots(1,3,figsize=(13.2,4.8))
fig.subplots_adjust(left=.06,right=.98,top=.74,bottom=.27,wspace=.31)
fig.text(.04,.895,'What does a conserved source change?',size=19,weight='bold')
fig.text(.04,.817,'LAW-0337    /    Finite time slab, D = 262144    ·    Right panel uses a separate 1+1 dimensional vacuum test',fontsize=11)
for a in ax:
    a.set_axisbelow(True);a.grid(axis='y',color='#dce5ed');a.tick_params(length=0,pad=4)
X=np.loadtxt('sources.dat');S=np.loadtxt('stress.dat')
for n,col,name in [(4,red,'Four layers'),(192,teal,'192 layers')]:
    d=X[(X[:,0]==262144)&(X[:,1]==n)&(X[:,3]==0)]
    e=S[(S[:,0]==262144)&(S[:,1]==n)]
    ax[0].plot(d[:,2],-d[:,5],'.-',ms=9,lw=2,color=col,label=name)
    ax[1].semilogy(e[:,2],abs(e[:,5]),'.-',ms=9,lw=2,color=col)
for a,title in zip(ax,('Clock response to dust','Optical response to internal stress','Detector variance at fixed boundary')):
    a.set_title(title,weight='bold',loc='left',fontsize=11,pad=11)
for a in ax[:2]:
    a.set_xticks(range(1,9));a.set_xlabel('Wave number × slab duration',labelpad=8)
ax[0].axhline(1,color=navy,ls=':',lw=1);ax[0].set_ylim(.2,1.08)
ax[0].legend(loc='lower left',frameon=False)
ax[1].axhline(.005,color=navy,ls='--',lw=1)
ax[1].text(1.1,.007,'Tolerance 0.005',size=9)
G=np.loadtxt('probe_grid.dat')
g=G[(G[:,0]==1)&(G[:,1]==200)]
for j,label,col in [(0,'Temporal',navy),(1,'Spatial',teal)]:
    x=np.arange(2)+(j-.5)*.34
    y=g[:,3+j]
    ax[2].bar(x,y,.32,color=col,label=label)
    for i,v in zip(x,y):ax[2].text(i,v+.045,'%.3f'%v,ha='center',fontsize=9)
ax[2].set_ylim(0,1.8)
ax[2].set_xticks([0,1],['0.56','1.44']);ax[2].set_xlabel('Separation in host units',labelpad=8)
ax[2].legend(frameon=False,loc='upper left')
fig.text(.04,.066,'Einstein dust amplitude = 1. The middle panel shows absolute delay per unit stress. The right panel uses a 200 × 200 product grid.',size=10)
fig.savefig('results.svg',metadata={'Date':None})
from pathlib import Path
p=Path('results.svg')
p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
