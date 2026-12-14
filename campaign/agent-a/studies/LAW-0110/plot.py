from audit import read
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
navy='#183755';red='#BD5035';green='#007A71'
mpl.rcParams.update({'font.size':10,'text.color':navy,'axes.labelcolor':navy,'axes.facecolor':'#F5F7FA','axes.edgecolor':'#E0E7EB','ytick.color':navy,'xtick.color':navy,'legend.frameon':False})
fig,axs=plt.subplots(2,2,figsize=(11.8,7.6))
fig.subplots_adjust(left=.085,top=.83,right=.97,bottom=.11,wspace=.25,hspace=.58)
fig.text(.085,.933,'Can a traveling wave entangle two clocks and leave no record?',fontsize=17,fontweight='bold')
fig.text(.085,.891,'Conditional simulation    /    Two local forces, an elastic line, a finite energy reference and movable supports',fontsize=11)
for ax,t in zip(axs.flat,['A    Signal arrives after a finite delay','B    Same calibration, different predictions','C    Timing information weakens correlations','D    Reset is sensitive to the supports']):
    ax.set_title(t,loc='left',fontsize=12,fontweight='bold',pad=10)
    ax.grid(axis='y',color='#DCE4EA');ax.set_axisbelow(True)
a=axs[0,0];v=read('wave');v=v[v['L']==2048]
a.plot(v['boundary_time'],v['cross_phase'],color=green,lw=2.4)
a.axvline(35.84321423192527*7/32,color=navy,ls='--',lw=1)
a.text(8.4,1.39,'First possible arrival',fontsize=9)
a.set(xlabel='Boundary time (model units)',ylabel='Mediated phase (radians)',ylim=(-.05,1.76))
a=axs[0,1];r=read('challenge')
for m,c,lab in [('fixed',green,'Fixed force'),('gap',red,'Force scales with gap')]:
    y=[.018130746060674555]+[float(r['neg'][(r['case']=='small'+str(n))&(r['L']==4096)&(r['rule']=='active')&(r['coupling']==m)][0]) for n in (8,32,128)]
    a.plot(range(4),y,'o-',color=c,label=lab,lw=2)
a.set(xticks=range(4),xticklabels=['1','1/8','1/32','1/128'],xlabel='Inner excitation relative to calibration',ylabel='Negativity',ylim=(-.02,.41))
a.legend(loc='center right')
a=axs[1,0];r=read('witness')
for m,c,lab in [('active',green,'Clock-dependent force'),('blind',navy,'Control')]:
    v=r[(r['law']=='fixed')&(r['support']=='1000')&(r['theta']==0)&(r['rule']==m)]
    a.plot(range(5),v['S'],'o-',label=lab,color=c,lw=2)
a.axhline(2,ls='--',lw=1,color=red);a.text(3.05,2.1,'CHSH limit',color=red,fontsize=9)
a.set(xticks=range(5),xticklabels=['No tag','0.1','0.01','0.001','0.0001'],xlabel='Timing uncertainty (model units)',ylabel='CHSH expectation',ylim=(0,2.8))
a.legend(loc='lower left',fontsize=8)
a=axs[1,1];r=read('mobile')
v=r[(r['rule']=='active')&(r['L']==1024)&np.isin(r['case'],['K10','K100','K1000','K10000'])]
a.bar(range(4),v['common'],color=[red,red,green,green],width=.64)
for i,y in enumerate(v['common']):a.text(i,y-.095,f'{100*y:.2f}%',ha='center',color='white',fontsize=9)
a.axhline(.99,ls='--',lw=1,color=navy)
a.set(xticks=range(4),xticklabels=['10','100','1,000','10,000'],xlabel='Support spring constant (normalized)',ylabel='Joint return probability',ylim=(0,1.08))
fig.text(.085,.022,'B–D include a one-step energy deposit. C and D use the smallest gap and cold supports. D compares to a freely evolving reference.',fontsize=9)
fig.savefig('summary.png',dpi=130)
