import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','svg.hashsalt':'345','text.color':'#132f45','axes.labelcolor':'#132f45','xtick.color':'#395467','ytick.color':'#395467','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b2c3cd'})
fig,(a,b,c)=plt.subplots(1,3,figsize=(14.3,5.1))
fig.subplots_adjust(left=.062,right=.98,bottom=.225,top=.74,wspace=.36)
fig.text(.045,.90,'Can one length set the mass, the signal rate and the expansion?',fontsize=18,weight='bold')
fig.text(.045,.815,'LAW-0345    /    Flat-patch de Sitter tests with one scalar and no extra vacuum source',fontsize=11)
teal='#007e78';red='#b54527';blue='#336488'
for ax,title in zip((a,b,c),['1   Direct light arrivals','2   Curvature response','3   Energy balance at the midpoint']):
    ax.grid(axis='y',alpha=.17)
    ax.set_axisbelow(True)
    ax.set_title(title,loc='left',fontsize=12,weight='bold',pad=13)
x=np.geomspace(.04,10,300)
a.loglog(x,-np.expm1(-x*x/12),color=teal,lw=2.3)
for mu in [.1,.3]:
    y=-np.expm1(-mu*mu/12)
    a.scatter(mu,y,c=red,zorder=5)
    a.annotate(f'{y:.3%}',(mu,y),xytext=(10,-8),textcoords='offset points',color=red)
a.set_xlabel('Mass / expansion rate');a.set_ylabel('Probability of at least one arrival')
a.set_ylim(1e-4,1.7)
data=np.loadtxt('patch.log',skiprows=1,usecols=(0,1,3))
z=np.loadtxt('precise.log',skiprows=1,usecols=(0,1,3))
k=np.vstack([z,[1,.1908049274,.324109168],data])
k=k[k[:,0].argsort()]
b.loglog(k[:,0],k[:,1],'o-',c=blue,label='Mean row',ms=4)
b.loglog(k[:,0],k[:,2],'s--',c=teal,label='Local action source',ms=4)
b.axvspan(8,25,color=red,alpha=.09)
b.set_xlabel('Length / Hubble radius');b.set_ylabel('Fraction of local Einstein target')
b.legend(frameon=False,loc='lower left')
mid=Path('cosmos.log').read_text().split('k=7.5 m H')[1].split('k=8 m H')[0]
v=[float(t.split('[')[2].split()[0]) for t in mid.splitlines() if t.startswith('d rho')]
vals=[1,k[np.argmin(abs(k[:,0]-22.80478823)),2],*map(abs,v)]
c.bar(range(4),vals,color=[blue,teal,teal,red],width=.55)
c.set_yscale('log');c.set_ylim(1e-24,1e3)
c.set_xticks(range(4),['Einstein','Local f(R)','ξ = 1/6','ξ = 1/2'])
c.set_ylabel('Magnitude / Einstein target')
for i,(m,t) in enumerate(zip(vals,['1','0.00105','+1.91e−22','−2.47e−20'])):
    c.text(i,m*3,t,ha='center',va='bottom',fontsize=8.5)
fig.text(.045,.04,'Red points use the prior mass ratios. Curves between computed curvature samples are guides. Right panel uses H = 6 billion GeV and length 7.5 × 10⁻²⁵ m. Signs label the scalar sources.',fontsize=9)
fig.savefig('results.svg',metadata={'Date':None})
