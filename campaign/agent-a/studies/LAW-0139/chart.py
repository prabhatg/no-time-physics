"""Exact model comparisons. No fitted data."""
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans',
                     'text.color':'#182f42','axes.labelcolor':'#182f42','axes.spines.left':False})
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,5.3),gridspec_kw={'width_ratios':[.85,1.2]})
fig.subplots_adjust(top=.74,bottom=.24,left=.085,right=.96,wspace=.28)
fig.text(.045,.91,'Allowing the stack to move reverses the phase difference',fontsize=18,weight='bold')
fig.text(.045,.839,'D4 orientifold   /   one-loop response   /   canonical fields   /   one background D3',fontsize=12)
blue,red,teal='#3864ab','#b64232','#007976'
a.barh([2,1,0],[14,8,16],color=[blue,teal,red],height=.53)
a.set_xlim(0,18);a.set_ylim(-.5,2.58)
a.set_yticks([]);a.set_xticks([0,4,8,12,16])
for i,(name,val) in enumerate([('ND relative',16),('ND fixed',8),('DD',14)]):
    a.text(.45,i,name,va='center',color='white',weight='bold')
    a.text(val+.4,i,str(val),va='center',weight='bold')
a.set_title('Forward coefficient',loc='left',weight='bold',pad=10)
a.set_xlabel('In units of 1/(16π² f⁴)')
t=np.linspace(0,2,501)
b.plot(t,np.cos(np.pi*t/2)**2,lw=3,color=blue,label='Probe')
b.plot(t,np.sin(np.pi*t/2)**2,lw=3,color=red,label='Stack')
b.set_xlim(0,2);b.set_ylim(-.025,1.04);b.set_yticks([0,.25,.5,.75,1])
b.set_xticks([0,.5,1,1.5,2],['0','π/2','π','3π/2','2π'])
b.set_title('ND flux from an initial probe displacement',loc='left',weight='bold',pad=10)
b.set_xlabel('Relative mode phase (radians)')
b.legend(loc='center',bbox_to_anchor=(.50,.54),frameon=False)
for ax in (a,b):
    ax.set_axisbelow(True);ax.grid(color='#e6ebf0',axis='x' if ax==a else 'y')
    ax.spines['bottom'].set_color('#a7b2bb');ax.tick_params(length=0,pad=7)
fig.text(.045,.056,'Left   DD minus ND gives +6 fixed and −2 relative.      Right   The free center is retained. Total flux stays at one.',fontsize=11)
fig.savefig('comparison.png',dpi=145)
