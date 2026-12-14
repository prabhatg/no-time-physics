import csv,numpy as np
import matplotlib as mpl
mpl.use('Agg')
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'LAW-0105','font.size':10,
                     'axes.spines.right':False,'axes.spines.top':False,'axes.titleweight':'bold'})
import matplotlib.pyplot as plt
blue,red,green,gray='#164f85','#b04216','#007766','#536572'
fig,axs=plt.subplots(2,2,figsize=(11.4,7.3),layout='constrained')
a,b,c,d=axs.flat
def load(name):return np.loadtxt(name+'.csv',delimiter=',',skiprows=1)
def rows(name):return list(csv.DictReader(open(name+'.csv')))
x=np.linspace(0,1,100)
s=11/13
data=load('blind')
for i,(label,color,w) in enumerate([('Uniform',gray,np.ones_like(x)),('Accelerated',blue,1+.1*x),
                                      ('Stellar interior',red,(3*s-np.cos(np.arccos(s)*x))/(3*s-1))]):
    A=data[(data[:,0]==i)&(data[:,2]==1),3:]
    A=A[1:]-A[0]
    u=np.r_[1,np.linalg.lstsq(A[:,1:],-A[:,0],rcond=None)[0]]
    a.plot(x,w,color=color,label=label)
    a.plot(np.linspace(0,1,5),u,'o',mfc='white',mec=color,mew=1.6,ms=6)
a.set(title='A    Weights recovered from energy changes',xlabel='Fraction of proper radial distance',ylabel='Rate relative to station A')
a.legend(frameon=False,loc='upper left')
q=load('inferred');z=load('comparison')
idx=np.arange(3)
b.bar(idx-.17,q[:,4].reshape(3,3).mean(0)/40,width=.34,color=gray,label='Fit four free weights')
b.bar(idx+.17,
      np.array([np.trace(z[j::3,2:5])/120 for j in range(3)]),width=.34,color=green,label='Test three fixed profiles')
b.set_xticks(idx,['10⁻⁷','10⁻⁵','10⁻³'])
b.set(title='B    Prior knowledge changes the result',ylabel='Correct profile (%)',xlabel='Energy error per change (ε, one standard deviation)',ylim=(0,128))
b.set_yticks(np.arange(0,101,25))
b.legend(frameon=False,ncol=2,loc='upper center',fontsize=9)
g=load('gate')
for j,l,col in [(1.1,'Shared weight',blue),(1,'Unweighted transfer',red)]:
    q=g[g[:,0]==j]
    c.plot(q[:,1],q[:,2],color=col,label=l,lw=2)
c.set(title='C    A finite gate transfers one excitation',xlabel='Gate duration (ℏ/ε)',ylabel='Transfer probability')
c.legend(frameon=False)
r=rows('metric')
for tag,col,label in [('base',blue,'Excitation'),('dissolve',red,'With support'),('mixed',green,'Half visible')]:
    q=np.array([[float(u[k]) for k in ['x','phi','psi']] for u in r if u['case']==tag and u['k']=='1500' and u['free']=='1'])
    d.semilogx(q[:,0],q[:,1]-q[:,2],lw=2,color=col,label=label)
d.set(title='D    Free radiation changes the metric',xlabel='Scaled expansion x at k = 1,500 Mpc⁻¹',ylabel='Potential difference Φ − Ψ')
d.legend(frameon=False,fontsize=9)
for ax in axs.flat:ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
fig.savefig('results.svg',metadata={'Date':None})
from pathlib import Path
path=Path('results.svg')
path.write_text(''.join(line.rstrip()+'\n' for line in path.read_text().splitlines()))
