import numpy as np, matplotlib as mpl
mpl.use('Agg')
mpl.rcParams.update({'svg.hashsalt':'LAW-0100','svg.fonttype':'none','font.size':10,
    'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
    'axes.edgecolor':'#abb5bd','text.color':'#142f46','axes.labelcolor':'#21364a'})
import matplotlib.pyplot as plt
from pathlib import Path
fig,ax=plt.subplots(2,2,figsize=(12,8))
fig.subplots_adjust(left=.085,right=.97,top=.825,hspace=.67,wspace=.32,bottom=.1)
fig.text(.065,.94,'What gravitates after the vacuum shift?',fontsize=22,weight='bold')
fig.text(.065,.89,'LAW-0100    /    Four tests of the difference between a constant and a physical response',fontsize=12)
a,b,c,d=ax.ravel()
red='#b33f25';blue='#124f84';green='#00796b'
for z in ax.ravel():
    z.grid(axis='y',color='#dbe3eb',linewidth=.7)
    z.set_axisbelow(True)
def data(name):return np.loadtxt(name+'.csv',delimiter=',',skiprows=1)
r=data('images')
for L,col in [(1,blue),(5,green)]:
    sub=r[(r[:,0]==1)&(r[:,1]==L)]
    a.plot(sub[:,2],sub[:,3],'o-',color=col,label='mL = %d'%L)
a.set_title('A   Spin transport changes the vacuum sum',loc='left',weight='bold',pad=11)
a.set(xlabel='Rotation in units of π',ylabel='Action density × L⁴')
a.legend(loc='lower right',frameon=False)
u=data('response')
b.stackplot(u[:,0],u[:,1],u[:,2],u[:,3],colors=[green,blue,'#e39f56'],labels=['Scalar','Fermion','Vector'])
b.set(xlabel='Invariant energy (GeV)',ylabel='Rate / massless scalar rate',xscale='log',ylim=(0,650),xlim=(10,3000))
b.set_title('B   Particle production adds across species',loc='left',weight='bold',pad=11)
b.legend(loc='upper left',ncol=3,frameon=False,fontsize=9)
w=data('weight');v=w[:,0]*1.1**4+(16-w[:,0])*.9**4
x=np.linspace(-.5,.5,101)
for mask,penalty,name,col in [(True,0,'Free',red),(True,.1,'Soft',blue),(w[:,0]==8,0,'Fixed',green)]:
    weights=np.exp(w[:,3][None,:]-310-x[:,None]*v-penalty*(w[:,0]-8)**2)*mask
    c.plot(x,weights@v/weights.sum(1),label=name,color=col,lw=2)
c.set_title('C   Only the exact constraint removes drift',loc='left',weight='bold',pad=11)
c.set(xlabel='Added uniform density (lattice units)',ylabel='Mean lattice volume')
c.legend(loc='upper right',frameon=False,ncol=3,fontsize=9)
r=data('boundary')
for V,col in [(.2,green),(.25,blue),(.3,red)]:
    rows=r[(r[:,0]==40)&(r[:,1]==0)&(r[:,2]==V)]
    d.plot(rows[:,3],rows[:,8],marker='o',label='V = %.2f'%V,color=col)
d.set_title('D   Boundary choices still change cosmic age',loc='left',weight='bold',pad=11)
d.set(xlabel='Mean Ricci scalar / (12 Href²)',ylabel='Elapsed proper time × Href')
d.legend(frameon=False,loc='upper right')
path=Path('results.svg')
fig.savefig(path,metadata={'Date':None})
path.write_text('\n'.join(x.rstrip() for x in path.read_text().splitlines())+'\n')
