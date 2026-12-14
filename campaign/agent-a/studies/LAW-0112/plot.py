from audit import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ink='#102d40';blue='#087c7e';red='#b2482b';gray='#647788';gold='#ad731b'
plt.rcParams.update({'font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':'#99a8b1','text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})
fig,axes=plt.subplots(2,2,figsize=(12,8),facecolor='#f6f8fa')
fig.subplots_adjust(top=.825,bottom=.127,left=.09,right=.955,wspace=.32,hspace=.56)
fig.text(.055,.931,'Which part of a clock signal has to travel?',fontsize=21,weight='bold')
fig.text(.055,.886,'LAW-0112     /     Simulated quantum links, finite controllers and a shared elastic field',fontsize=12,color=gray)
a,b,c,d=axes.flat
for ax,title in zip(axes.flat,['A    Two paths, one arrival record','B    Every missed click counts','C    Same total coupling to memory','D    The timer adds gravitating energy']):
    ax.set_title(title,loc='left',pad=11,weight='bold',fontsize=13)
p=rows('phase')
for key,color,label in [('S_plus',red,'+π/2 path'),('S_minus',gray,'−π/2 path')]:
    a.plot([float(i['phi']) for i in p],[float(i[key]) for i in p],color=color,lw=2.3,label=label)
a.axhline(num('scores',case='base',steps=128,scheme='local',phase=0),color=blue,lw=2.4,label='Local split')
a.set(xlabel='Correction to the transmitted phase (radians)',ylabel='CHSH score',xlim=(-pi,pi),ylim=(-1.48,2.8))
a.legend(ncol=3,frameon=False,loc='lower center',bbox_to_anchor=(.5,-.007),fontsize=8.5,columnspacing=1.3)
v=[num('pointer',L=128,bands=8),num('capture',L=128,slices=128,nominal=7.5),num('capture',L=128,slices=128,nominal=6.3),num('check',rule='local')]
b.bar(range(4),v,color=[gray,red,red,blue],width=.64)
for i,f in enumerate(v):b.text(i,f+(.18 if i==2 else .05),'%.3f'%f,ha='center',fontsize=10)
b.axhline(2.2,color=ink,ls='--',lw=.9);b.set_ylim(0,2.82)
b.set_xticks(range(4),['Timed\nsnapshot','End site\n7.5','End site\n6.3','Four sites\n7.5']);b.set_ylabel('CHSH score   •   target 2.2')
miss=[max(float(q['miss'+s]) for s in ['A0','A1','B0','B1'])*100 for q in [one('band',width=k,slices=256) for k in (1,4)]]
c.barh([1,0],miss,height=.5,color=[red,blue]);c.set_xlim(0,65);c.set_ylim(-.58,1.58)
c.set_yticks([1,0],['One site','Four sites'])
for i,v in enumerate(miss):c.text(v+1,1-i,'%.2f%%'%v,va='center',fontsize=11,weight='bold')
c.set_xlabel('Worst miss rate per active meter (%)')
m=rows('mass')
xx=[int(z['L']) for z in m];yy=[float(z['marginMin']) for z in m]
d.axhline(0,color=gray,lw=1);d.fill_between([0,512],0,-.18,color=red,alpha=.09)
d.plot(xx,yy,'o-',lw=2.3,color=blue);d.plot(xx[-1],yy[-1],'o',color=red)
d.set(xlabel='Controller length L',ylabel='Time before earliest signal',ylim=(-.18,.22),xticks=[0,128,256,384,512])
d.text(15,-.13,'Outside the timing window',color=red)
fig.text(.06,.042,'A uses the prescribed pulse.  B and C include finite quantum controllers.  D is a separate static estimate using mean controller energy.',fontsize=10,color=gray)
fig.savefig('summary.png',dpi=135)
