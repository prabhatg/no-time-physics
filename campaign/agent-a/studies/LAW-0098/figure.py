from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from stress import energy,lattice
import numpy as np
mpl.rcParams.update({'svg.hashsalt':'LAW-0098','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b9c8cd','text.color':'#132f46','ytick.color':'#345062','xtick.color':'#345062','axes.labelcolor':'#345062','axes.titleweight':'bold','svg.fonttype':'none'})
C=['#00756c','#b44e25','#193e60']
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,5.1),gridspec_kw={'width_ratios':[1.05,1]})
fig.subplots_adjust(left=.085,right=.963,top=.74,bottom=.24,wspace=.25)
fig.text(.035,.91,'The geometry holds locally, but the thermal history matters',weight='bold',size=17)
fig.text(.035,.837,'A coupled change in size and shape finds a nearby saddle. Populating the hidden modes changes expansion.',size=10.5)
for ax in [a,b]:
    ax.grid(axis='y',color='#dae3e7',lw=.7)
    ax.set_axisbelow(True);ax.tick_params(length=0,pad=6)
q=np.linspace(-.55,1.6,160)
grid=lattice(96)
v=np.array([energy(-.0221211674*t,-.0245973322*t,grid) for t in q])
a.plot(q,1000*v,lw=2.5,color=C[2])
a.scatter([0,1],[0,10.43135],s=46,color=[C[0],C[1]],zorder=3)
a.annotate('Local minimum',(0,0),xytext=(6,11),textcoords='offset points',color=C[0])
a.annotate('Saddle',(1,10.43135),xytext=(0,9),textcoords='offset points',ha='center',color=C[1])
a.set(xlim=(-.55,1.6),ylim=(-5,15),xlabel='Displacement along the line to the saddle',ylabel='Potential in thousandths of S⁴')
a.set_title('Energy along one escape direction',loc='left',pad=13)
gas=np.loadtxt('gas.csv',delimiter=',',skiprows=1)
cold=np.load('history.npz')['start']
for data,col,lab,offset in [(gas,C[1],'Thermal initial population',.09),(cold,C[0],'Cold hidden sector',.075)]:
    t,y=data[:,0],data[:,5]
    b.plot(t,y,lw=2.5,color=col)
    b.text(19.7,y[-1]+offset,f'{lab}   {y[-1]:.3f}',ha='right',color=col,fontsize=10)
b.set(xlabel='Einstein-frame time in reduced Planck mass / S²',xlim=(0,20),ylim=(.94,3.55))
b.set_title('Cosmic scale factor from the same initial size',loc='left',pad=13)
fig.text(.035,.055,'The two runs begin with equal visible radiation. The hot run includes the additional energy of 32,768 periodic bosonic modes.',fontsize=9.5)
fig.savefig('stability.svg',metadata={'Date':None})
p=Path('stability.svg');p.write_text(''.join(line.rstrip()+'\n' for line in p.read_text().splitlines()))
