import matplotlib.pyplot as plt
import numpy as np
from modes import threshold,gap,zero
ink='#142D40';dark='#096D70';red='#AC431C'
plt.rcParams.update({'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,
                     'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
                     'font.size':10,'axes.edgecolor':'#AEC3CC','font.family':'DejaVu Sans'})
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.5),gridspec_kw={'width_ratios':[1,1.5]})
fig.subplots_adjust(top=.76,left=.07,right=.97,bottom=.22,wspace=.28)
fig.text(.045,.91,'Two tests of a shared field geometry',fontsize=18,weight='bold')
a.set_title('Rigid theory  /  two-loop slope shift',loc='left',pad=12,weight='bold',fontsize=11)
b.set_title('Finite string scale  /  DD minus upper ND response',loc='left',pad=12,weight='bold',fontsize=11)
for ax in a,b:
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#DCE6EA',linewidth=.8)
    ax.tick_params(length=0,pad=6)
    ax.axhline(0,color=ink,linewidth=.8)
p=np.array([2,3])
u=-p*32*(1-np.log(2))/(3*np.pi**2);v=-32*p*np.log(2)/np.pi**2
a.bar(p,u,width=.55,color=red,label='Vertex')
a.bar(p,v,width=.55,bottom=u,color=dark,label='Canonical variables')
for x,y in zip(p,u+v):a.text(x,y-.28,f'{y:.3f}',ha='center',va='top',weight='bold')
a.set(xticks=p,xticklabels=['USp(4)','USp(6)'],ylabel=r'Candidate $\delta/g^2$',ylim=(-9.3,1),xlim=(1.45,3.55))
a.legend(ncol=2,loc='upper center',bbox_to_anchor=(.5,-.15),frameon=False,fontsize=9)
r=np.geomspace(.005,10,180)
F=np.array([threshold(z) for z in r])
b.semilogx(r,F-8,color=red,lw=2.4,ls='--',label='Loop only')
b.semilogx(r,[gap(1,e,4*np.pi*z*z/.01) for z,e in zip(r,F)],color=dark,lw=2.5,label='Disk + loop')
z=zero(1,.01)
b.scatter([z],[0],color=ink,zorder=3)
b.annotate('r = 0.06140',(z,0),xytext=(14,-19),textcoords='offset points',weight='bold')
b.set(ylim=(-6.6,6.6),xlim=(.005,10),xlabel=r'$r=2\pi\alpha^\prime m^2$')
b.legend(frameon=False,loc='lower left',fontsize=9)
b.text(.02,.90,r'$N=1,\quad g_s=0.01$',transform=b.transAxes)
fig.text(.046,.024,'Model calculations in different limits. The right panel diagonalizes the truncated contact matrix at zero ND displacement.',fontsize=9)
fig.savefig('comparison.png',dpi=150)
