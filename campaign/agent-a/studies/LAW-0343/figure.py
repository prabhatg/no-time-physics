import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','svg.hashsalt':'343','text.color':'#132f45','axes.labelcolor':'#132f45','xtick.color':'#395467','ytick.color':'#395467','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b2c3cd'})
fig,(a,b,c)=plt.subplots(1,3,figsize=(13.8,4.9))
fig.subplots_adjust(left=.065,right=.98,bottom=.21,top=.73,wspace=.35)
fig.text(.045,.895,'What survives on a single order?',fontsize=18,weight='bold')
fig.text(.045,.815,'LAW-0343    /    Three tests of the null signal model on synthetic records',fontsize=11)
teal='#007e78';red='#b54527';blue='#336488'
for ax,title in zip((a,b,c),['Uniform pulse','Three quantum probes','Echo geometry']):
    ax.grid(axis='y',alpha=.17)
    ax.set_axisbelow(True)
    ax.set_title(title,loc='left',fontsize=12,weight='bold',pad=13)
q=np.loadtxt('pulses.dat')
for lam,col in [(64,red),(1024,teal)]:
    v=q[(q[:,1]==1)&(q[:,2]==lam),4:8]
    tar=np.array([float(l.split()[18]) for l in Path('pulses.log').read_text().splitlines()[:4]])
    a.plot(['0','3','12','40'],np.mean((v/tar-1)**2,axis=0)**.5,'o-',color=col,label=f'{lam} pilots')
a.axhline(.05,c=blue,ls='--')
a.set_yscale('log')
a.set_xlabel('Mass × pulse lookback')
a.set_ylabel('Relative batch RMS')
a.legend(loc='upper left',frameon=False)
q=np.loadtxt('ports.dat')
for k in [10,14,18]:
    v=q[q[:,0]==k,5:].max(axis=1)
    b.scatter([k]*len(v),v,s=12,color=teal,alpha=.28)
    b.scatter(k,v.mean(),s=50,color=red,marker='D',zorder=5)
b.set_yscale('log')
b.axhline(.01,c=blue,ls='--')
b.set_xticks([10,14,18],['1,024','16,384','262,144'])
b.set_xlabel('Independent clusters')
b.set_ylabel('Largest added variance / reference')
v=np.array([[.551,.551],[.556,.552],[.569,.570],[.535,.562],[.562,.569],[.493,.687]])
c.scatter(range(6),v[:,0],s=40,c=teal,label='Duration')
c.scatter(range(6),v[:,1],s=46,c=red,marker='x',label='Length')
c.set_ylim(.4,.86)
c.set_xticks(range(6),['0','1','−1','2','−2','3'])
c.set_xlabel('Expansion parameter b')
c.set_ylabel('Relative RMS (%)')
c.legend(frameon=False,ncol=2,loc='upper center')
fig.text(.045,.035,'Dashed lines give the 5% pulse and 1% quantum targets. Red diamonds show means. Echo precision assumes the exponential family.',fontsize=9)
fig.savefig('results.svg',metadata={'Date':None})
