import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','svg.hashsalt':'344','text.color':'#132f45','axes.labelcolor':'#132f45','xtick.color':'#395467','ytick.color':'#395467','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b2c3cd'})
fig,(a,b,c)=plt.subplots(1,3,figsize=(14.3,5.1))
fig.subplots_adjust(left=.062,right=.98,bottom=.225,top=.74,wspace=.36)
fig.text(.045,.90,'Can two earlier signals prepare a quantum field?',fontsize=18,weight='bold')
fig.text(.045,.815,'LAW-0344    /    Finite readings, state preparation and a challenge to locality',fontsize=11)
teal='#007e78';red='#b54527';blue='#336488'
for ax,title in zip((a,b,c),['Held-out response at lag 3','Preparation error bound','State on a fixed time slab']):
    ax.grid(axis='y',alpha=.17)
    ax.set_axisbelow(True)
    ax.set_title(title,loc='left',fontsize=12,weight='bold',pad=13)
    ax.axhline(.01,color=blue,ls='--',lw=1)
    ax.set_yscale('log')
p=np.loadtxt('trials.dat')
q=np.loadtxt('strata.dat')
for data,offset,name,col in [(p[p[:,0]==65536,2:].reshape(-1,3,3,2),-.08,'Cluster',red),(q.reshape(-1,3,3,3),.08,'Directed',teal)]:
    for k in range(3):
        B,G,H=data[:,:,k,1].T
        w=np.hypot((k+1)*np.pi,3)
        amp=np.sinc(.05*w/np.pi)**2/w
        Y=abs((G**2/B-B-H)/amp)
        Y[(B<=0)|(abs(G)>=2*B)]=np.inf
        a.scatter(k+1+offset,np.median(Y),color=col,s=45,label=name if k==0 else None)
a.set_xticks([1,2,3],['π','2π','3π'])
a.set_xlim(.6,3.4);a.set_ylim(.0006,3)
a.set_ylabel('Median error / mode amplitude')
a.set_xlabel('Spatial momentum at m = 3')
a.legend(frameon=False,ncol=2,loc='upper center')
for f,name,col in [('shears.log','Direct',red),('accelerate.log','Factored',teal)]:
    import re
    v=[float(re.findall(r'\[([^ ]+)',l)[int(name=='Factored')]) for l in Path(f).read_text().splitlines() if ' .99 ' in l and l.startswith('r n ')]
    b.plot(range(4),np.array(v[:4]),marker='o',c=col,label=name)
b.set_xticks(range(4),['2','8','32','128'])
b.set_xlabel('Degree in C² at |C| ≤ 0.99');b.set_ylabel('Uniform relative bound')
b.legend(frameon=False,loc='lower left')
q=np.loadtxt('slab.dat')
for j,col,name in [(2,red,'Hard, signal'),(3,'#d78456','Hard, null'),(4,teal,'Soft, signal'),(5,'#3495b0','Soft, null')]:
    v=[np.median(q[q[:,0]==k,j]) for k in [256,4096,65536]]
    c.plot(np.arange(3),v,c=col,marker='o' if j%2==0 else 's',label=name)
c.set_xticks(range(3),['256','4,096','65,536'])
c.set_ylim(.002,2)
c.set_xlabel('Cone intensity in slab units')
c.set_ylabel('Median error / reference variance')
c.legend(loc='upper center',frameon=False,ncol=2,fontsize=8)
fig.text(.045,.04,'Dashed lines mark 1%. Each panel uses a different test. Directed sampling requires a known source geometry. Preparation bounds assume a certified spectral band.',fontsize=9)
fig.savefig('results.svg',metadata={'Date':None})
