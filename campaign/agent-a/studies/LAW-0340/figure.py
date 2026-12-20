import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','svg.hashsalt':'340','text.color':'#132f45','axes.labelcolor':'#132f45','xtick.color':'#395467','ytick.color':'#395467','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b2c3cd'})
from scipy.special import expi
fig,(a,b,c)=plt.subplots(1,3,figsize=(13,4.8))
fig.subplots_adjust(left=.06,right=.98,bottom=.24,top=.74,wspace=.34)
fig.text(.04,.90,'What survives a change of scale?',fontsize=18,weight='bold')
fig.text(.04,.825,'LAW-0340     /     Scalar response in four dimensions and independent record tests in two',fontsize=11)
good='#007768';bad='#b84721';blue='#375797'
for ax in (a,b,c):
    ax.grid(axis='y',color='#e3eaee');ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=5)
t=np.linspace(.01,16,500);x=t/2;q=x*x*(3-x)*np.exp(-x)
w=q/((-2*x+x*x+q*expi(x))**2+(np.pi*q)**2)
a.set_title('A    Spectral density at zero mass',loc='left',weight='bold',fontsize=10)
a.axhline(0,color='#88979c',lw=.8)
a.plot(t,w,c=bad,label='Direct inverse',lw=2)
a.plot(t,w*(1-t/6),c=good,label='Derivative response',lw=2)
a.set(xlabel='Dimensionless squared mass',xlim=(0,16))
a.legend(frameon=False)
b.set_title('B    Fixed length fails at large L',loc='left',weight='bold',fontsize=10)
L=np.logspace(-18,0,100);S=(1.616255e-35/3)**2*L**3/1e-95
b.fill_between(L,.07*S,16000*S,color=blue,alpha=.22)
b.loglog(L,.07*S,c=blue,lw=2,label='SD lower bound')
b.axhline(.05,c=bad,ls='--',label='5% test')
b.set(xlabel='Source extent L (m)',xticks=[1e-18,1e-12,1e-6,1.],yticks=[1e-30,1e-15,1,1e15,1e30])
b.legend(frameon=False,loc='upper left')
c.set_title('C    RMS error on Poisson orders',loc='left',weight='bold',fontsize=10)
raw=np.loadtxt('instruments.dat')
ns=[64,256,1024,4096]
for j,(label,col) in enumerate(zip(['Longest chain','Count clock','Ruler','Near-null ruler'],[bad,good,blue,'#736782'])):
    y=[np.mean((raw[raw[:,0]==n,3+j]/np.sqrt(.42 if j<2 else .2)-1)**2)**.5 for n in ns]
    c.semilogy(range(4),y,'o-',color=col,label=label)
c.set(xticks=range(4),xticklabels=ns,xlabel='Mean number of events',ylim=(.009,1.35))
c.axhline(.05,c='#778088',ls='--')
fig.text(.04,.055,'A   Unit atom at zero omitted.      B   Point reading with k = 10⁻¹⁹ m and event spacing set to one third of the Planck length.',fontsize=9)
c.legend(frameon=False,loc='lower left',bbox_to_anchor=(-.10,-.455),ncol=2,fontsize=8)
fig.savefig('results.svg',metadata={'Date':None})
