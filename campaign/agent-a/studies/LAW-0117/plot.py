import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from readers import rows
import numpy as np
blue='#135789'; orange='#b44520'; navy='#182e48'; teal='#08756a';gray='#52687a'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
                     'axes.edgecolor':'#a6b3bc','axes.labelcolor':navy,'text.color':navy,
                     'xtick.color':gray,'ytick.color':gray,'legend.frameon':False})
fig,axes=plt.subplots(1,3,figsize=(13,5.5))
fig.subplots_adjust(left=.07,right=.98,top=.74,bottom=.26,wspace=.41)
fig.text(.05,.90,'When do two echoes reveal the direction of radiation?',fontsize=20,weight='bold')
fig.text(.05,.832,'LAW-0117     /     Simulated receiver     /     Blue indicates positive outgoing momentum. Orange indicates negative.',color=gray,fontsize=11)
a,b,c=axes
for ax,title in zip(axes,['A   Outer echoes coincide','B   Two extra echoes resolve the grid','C   Close frequencies defeat the reader']):
    ax.set_title(title,loc='left',pad=14,fontsize=10.5,weight='bold')
    ax.set_axisbelow(True)
    ax.grid(axis='y',lw=.6,color='#d5dfe6')
for s,color,style in [('+1',blue,'-'),('-1',orange,'--')]:
    r=[x for x in rows('records') if x['case']=='H0'+s+'+1']
    v=[[int(x['receiveA'])-int(x['launchA'])-80000 for x in r if int(x['side'])==j] for j in [1,-1]]
    a.plot(*v,ls=style,c=color,lw=2)
a.set(xlabel='Right delay change (A ticks)',ylabel='Left delay change (A ticks)')
a.text(.05,.89,'22 matched returns per arm',transform=a.transAxes,fontsize=9)
for sign,color,mark in [('1',blue,'o'),('-1',orange,'s')]:
    r=[x for x in rows('counts') if x['first']=='+1' and x['sign']==sign]
    b.scatter([int(x['right'])-20000 for x in r],[int(x['left'])-20000 for x in r],color=color,marker=mark,s=52)
b.set(xlabel='Right interior delay change (A ticks)',ylabel='Left interior delay change (A ticks)',xlim=(460,1310),ylim=(580,1490))
b.annotate('',xy=(541,1411),xytext=(541,1258),arrowprops=dict(arrowstyle='<->',color=navy))
b.text(605,1320,'153 ticks',fontsize=9)
g=rows('challenge')
for k,col in [('positive',blue),('negative',orange)]:
    c.plot(range(5),[float(r[k])*1e13 for r in g],'o-',color=col,lw=1.5)
c.set(xticks=range(5),xticklabels=['.940','.942','.944','.946','.948'],xlabel='Center angular frequency',ylabel='Outgoing impulse (× 10⁻¹³)',ylim=(-3.5,3.5),xlim=(-.4,4.5))
c.axvspan(3.65,4.35,color='#e1f2ed',zorder=-2)
for i,r in enumerate(g):
    c.text(i,0,r['differences'],ha='center',va='center',fontsize=11,weight='bold',color=teal if i==4 else navy)
c.text(.06,.60,'Differing digital fields',transform=c.transAxes,fontsize=9)
fig.text(.05,.105,'A    Both traces use the same 44 returns in count space.       B    Right arm launched first, 20 frequency pairs.       C    Frequencies differ by 0.0002.',fontsize=9,color=gray)
fig.text(.05,.052,'One A tick is 1/40,000 of a resting model time unit. The highlighted pair has identical records and opposite impulse signs.',fontsize=10,color=navy)
plt.savefig('summary.png',dpi=140)
