import matplotlib as mpl
mpl.use('Agg')
mpl.rcParams.update({'svg.hashsalt':'LAW-0099','svg.fonttype':'none','font.size':10,
                     'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
                     'axes.edgecolor':'#aaaaaa','text.color':'#11293e','axes.labelcolor':'#23394d'})
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
fig,axs=plt.subplots(2,2,figsize=(12,8))
fig.subplots_adjust(left=.09,right=.97,top=.82,hspace=.67,wspace=.32,bottom=.12)
fig.text(.06,.938,'What survives when the fields can move?',fontsize=22,weight='bold')
fig.text(.06,.89,'LAW-0099     /     Four conditional calculations in dimensionless units',fontsize=12)
a,b,c,d=axs.ravel()
red='#b33f25';blue='#124f84';green='#00796b'
for ax in axs.ravel():
    ax.grid(axis='y',color='#dbe3eb',linewidth=.7)
    ax.set_axisbelow(True)
r=np.loadtxt('roll.csv',delimiter=',',skiprows=1)
a.plot(r[:,0],1000*(r[:,1]-r[:,9]),c=blue)
a.set_title('A   Equal initial masses, different trajectories',loc='left',weight='bold',pad=12)
a.set(xlabel='Proper time in Mp/S²',ylabel='1,000 × (q₁ sinh − q₁ linear)')
z=np.linspace(-1,1,101)
b.plot(z,5*z/3,c=red,label='Original')
b.plot(z,2+5*z/3,c=green,label='Added interaction')
b.axhline(0,lw=1,c='#283949')
b.set(xlabel='Real part of the normalized complex bilinear',ylabel='Relaxed quartic coefficient')
b.set_title('B   A flat direction can lower the energy',loc='left',weight='bold',pad=12)
b.legend(frameon=False,loc='upper left')
s=[float(line.split()[4].lstrip('[')) for line in open('profiles.log') if line.startswith('descent result') and ' 128 ' in line]
c.barh(['Basin 1','Basin 2'],s,color=[red,blue],height=.5)
c.set_xscale('log');c.set_xlim(.00001,1.1)
c.axvspan(.02023,.02376,color=green,alpha=.45)
c.text(.028,.48,'Input interval',color=green)
c.set_title('C   Both relaxed profiles miss the mixing target',loc='left',weight='bold',pad=12)
c.set_xlabel('Electron fraction of the third state')
t,A,M,V,R,P,H,S=np.loadtxt('thermal.csv',delimiter=',',skiprows=1).T
d.plot(t,100*R/V,c=blue,label='1% branching')
d.axhline(1,c=red,ls='--',label='Energy budget')
i=np.argmax(V)
t0=np.interp(.001,V[i:][::-1],t[i:][::-1])
d.scatter([t0],[np.interp(t0,t,100*R/V)],s=40,color=blue)
d.set_title('D   Massive decay products outlast radiation',loc='left',weight='bold',pad=12)
d.set(xlabel='Proper time in Mp/S²',ylabel='Hidden / visible energy (%)',ylim=(.83,1.8))
d.legend(frameon=False,loc='upper left')
path=Path('results.svg')
fig.savefig(path,metadata={'Date':None})
path.write_text('\n'.join(x.rstrip() for x in path.read_text().splitlines())+'\n')
