from pathlib import Path
import numpy as np,matplotlib as mpl
mpl.use('Agg')
mpl.rcParams.update({'svg.hashsalt':'LAW-0101','svg.fonttype':'none','font.size':10,
 'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
 'axes.edgecolor':'#a6b3bf','text.color':'#15314a','axes.labelcolor':'#21364a'})
import matplotlib.pyplot as plt
fig,axs=plt.subplots(2,2,figsize=(12,8.4))
fig.subplots_adjust(left=.087,right=.97,top=.827,hspace=.64,wspace=.35,bottom=.105)
fig.text(.055,.938,'Which changes can an internal observer see?',fontsize=21,weight='bold')
fig.text(.055,.89,'LAW-0101     /     Quantum reference, fluctuating fields and the thermal history',fontsize=12)
blue='#144e80';red='#b24228';green='#00796b'
a,b,c,d=axs.ravel()
for z in axs.ravel():
    z.grid(axis='y',color='#dbe3eb',linewidth=.7);z.set_axisbelow(True)
def table(name):return np.loadtxt(name+'.csv',delimiter=',',skiprows=1)
t=table('memory')
for w,col,label in [(0,blue,'Recorded'),(np.inf,red,'Coherent selection')]:
    v=t[t[:,1]==w]
    a.scatter(np.arange(3),v[:,3],color=col,label=label,s=44)
a.set_xticks(np.arange(3),['0','0.37','7'])
a.set(xlim=(-.3,2.3),ylim=(.25,1),ylabel='Conditional probability for B',xlabel='Common offset in clock units')
a.set_title('A   Comparing clocks with different records',loc='left',weight='bold',pad=12)
a.legend(loc='upper left',frameon=False)
g=table('chains')
obs=np.array([g[g[:,0]==k,7] for k in range(3)])
b.bar(np.arange(3),obs.mean(1),yerr=obs.std(1,ddof=1)/2,capsize=3,color=[red,blue,green])
b.axhline(0,lw=1,color=green)
b.set_xticks(np.arange(3),['Free','Soft penalty','Fixed'])
b.set(ylabel='Change in mean volume',xlabel='Boundary condition',ylim=(-5.6,.5))
b.set_title('B   A uniform energy shift on the lattice',loc='left',weight='bold',pad=12)
u=table('thermal')
r=u[(u[:,1]==1)&(u[:,4]==2048)&(u[:,2]==159.5)&(u[:,3]==1)]
c.bar(np.arange(4),r[:,10],width=.62,color=[blue,green,green,green])
c.axhline(.12,color=red,lw=1.5,ls='--',label='Inherited target')
c.set_xticks(np.arange(4),['40','80','200','500'])
c.set(xlabel='Initial temperature (GeV)',ylabel='Cold density parameter ω',ylim=(0,.317))
c.legend(frameon=False,loc='upper left')
c.set_title('C   One coupling across four preparations',loc='left',weight='bold',pad=12)
s=table('series')
for R,k,col,ls,label in [(500,2,green,'-','500 GeV, two constraints'),(500,1,red,'--','500 GeV, shared constant'),(40,2,blue,'-','40 GeV, either model')]:
    q=s[(s[:,0]==R)&(s[:,1]==k)]
    d.plot(q[:,2],q[:,3]/q[:,2],color=col,ls=ls,label=label,lw=2)
d.set_title('D   Growth with the same initial perturbation',loc='left',weight='bold',pad=12)
d.set(xlabel='Scale factor',ylabel='Growth D / a',ylim=(.838,1.006))
d.legend(frameon=False,loc='lower left',fontsize=9)
path=Path('results.svg');fig.savefig(path,metadata={'Date':None})
path.write_text('\n'.join(x.rstrip() for x in path.read_text().splitlines())+'\n')
