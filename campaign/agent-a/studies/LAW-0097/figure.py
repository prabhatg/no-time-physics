import matplotlib as mpl
mpl.use('Agg')
import numpy as np,json,matplotlib.pyplot as plt
from pathlib import Path
mpl.rcParams.update({'svg.hashsalt':'LAW-0097','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b9c8cd','text.color':'#132f46','ytick.color':'#345062','xtick.color':'#345062','axes.labelcolor':'#345062','axes.titleweight':'bold','svg.fonttype':'none'})
fig,(a,b,c)=plt.subplots(1,3,figsize=(12,4.9),gridspec_kw={'width_ratios':[1.2,1,1]})
fig.subplots_adjust(left=.06,right=.975,top=.71,bottom=.25,wspace=.32)
C=['#04736b','#bb542d','#183d60']
fig.text(.033,.9,'How a dynamical radius changes matter and light',fontsize=18,weight='bold')
fig.text(.033,.82,'Nonlinear simulation   /   Two incoming charged waves   /   The last panel adds a restoring potential',fontsize=11)
for ax in (a,b,c):
    ax.grid(axis='y',color='#dce6e8')
    ax.tick_params(length=0,pad=5)
    ax.set_axisbelow(True)
q=np.load('samples.npz')
for name,label,col in [('unlike','Opposite charges',0),('like','Like charges',1)]:
    v=q[name]
    a.plot(v[:,0],v[:,15],color=C[col],lw=2.25,label=label)
a.set_title('Radius field at the probe',loc='left',pad=13)
a.legend(loc='upper left',frameon=False,fontsize=9)
a.set_xlabel('Simulation coordinate')
a.set_xlim(0,24);a.set_ylim(0,.065);a.set_xticks([0,6,12,18,24])
d=json.load(open('runs.json'))
x=np.arange(2)
for j,k in enumerate(['phase','plain']):
    b.bar(x+(.34*j-.17),[-u[k] for u in d['unlike'][-1]['probes']],.32,color=C[j],label=['Full coupling','Lapse only'][j])
b.legend(frameon=False,loc='upper left',fontsize=9)
b.set_xticks(x,['Probe 1','Probe 2']);b.set_ylim(0,3.25)
b.set_title('Phase lag in radians',loc='left',pad=13)
b.set_xlabel('Opposite charges')
s=json.load(open('screen.json'))
y=[v[1][5] for v in s.values()]
c.semilogy([float(k) for k in s],y,'o-',lw=2.2,color=C[2])
c.set_xticks([0,.5,2,4],['0','0.5','2','4'])
c.set_xlabel('Restoring mass in model units')
c.set_title('Largest flavor probability shift',loc='left',pad=13)
c.set_ylim(.0003,.5)
for k,v in [(0,y[0]),(4,y[-1])]:
    c.annotate(f'{v:.5f}',(k,v),xytext=(8 if k==0 else -8,0),textcoords='offset points',ha='left' if k==0 else 'right',va='center',fontsize=9)
fig.text(.033,.065,'The flavor shift compares a changing torus shape with a fixed shape in the same metric. The torus acts as a test system.',fontsize=10)
fig.savefig('response.svg',metadata={'Date':None})
p=Path('response.svg');p.write_text(''.join(s.rstrip()+'\n' for s in p.read_text().splitlines()))
