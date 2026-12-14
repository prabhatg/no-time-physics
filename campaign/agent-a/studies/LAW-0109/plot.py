import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
def table(name):
    z=np.genfromtxt(name+'.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
    return {r['name']:r for r in z if r['active']==1 and r['N']==33}
base=table('results');loc=table('local');bound=table('binding');rev=table('follow')
navy='#243958';red='#B64935';green='#0A786F'
mpl.rcParams.update({'font.size':10,'axes.facecolor':'#F5F7FA','axes.edgecolor':'#F5F7FA','text.color':navy,'axes.labelcolor':navy,'xtick.color':navy,'ytick.color':navy})
fig,axes=plt.subplots(2,2,figsize=(11,7.3))
fig.subplots_adjust(left=.085,top=.84,right=.97,bottom=.105,wspace=.26,hspace=.55)
fig.text(.085,.935,'Which energy belongs in the gravitational source?',fontsize=18,fontweight='bold')
fig.text(.085,.899,'Two quantum clocks   /   33 occupied reference levels   /   one step deposited on the high-line branch',fontsize=11)
for ax,t in zip(axes.flat,['A    Same controller, different energy law','B    A second design and its no-flip control','C    Reference return depends on tuning','D    The first crossing misses its target']):
    ax.set_title(t,loc='left',fontsize=12,fontweight='bold',pad=10)
    ax.grid(axis='y',color='#DEE6EB');ax.set_axisbelow(True)
def bars(ax,names,vals,cs,ylabel,top,tick):
    ax.bar(names,vals,width=.52,color=cs)
    for i,y in enumerate(vals):ax.text(i,y+.023*top,format(y,'.4f'),ha='center')
    ax.set(ylim=(0,top),ylabel=ylabel)
    ax.axhline(tick,ls='--',lw=1,color=navy)
bars(axes[0,0],['Motion added outside','Motion inside binding'],[loc['local22']['negativity'],bound['bound']['negativity']],[navy,red],'Negativity',.48,.2)
bars(axes[0,1],['With flips','No flips'],[bound[n]['negativity'] for n in ['double','idle']],[green,navy],'Negativity',.48,.2)
ax=axes[1,0]
v=[bound[n]['ground'] for n in ['bound','double','late']]
ax.bar(['First design','Retuned','1% longer'],v,width=.52,color=[red,green,red])
for i,y in enumerate(v):ax.text(i,y-.10,format(y,'.4f'),ha='center',color='white',fontweight='bold')
ax.axhline(.99,ls='--',lw=1,color=navy);ax.set(ylim=(0,1.06),ylabel='Joint return probability')
ax=axes[1,1]
e=np.arange(16,27,2)
ax.plot(e,[base['band'+str(i)]['first'] for i in e],color=navy,marker='o',label='Original packet')
ax.scatter([26],[rev['narrow']['first']],color=green,s=55,label='Narrower packet')
ax.axhline(.99,ls='--',lw=1,color=navy)
ax.set(ylim=(.93,1.005),xticks=e,xlabel='Ring size exponent  (sites = 2 to this power)',ylabel='First segment hit probability')
ax.legend(loc='lower right',frameon=False)
fig.text(.085,.022,'Dashed lines mark the study thresholds. Panels A–C use motion between neighboring sites. Panel D uses the initial dense generator.',fontsize=9)
fig.savefig('summary.png',dpi=125)
