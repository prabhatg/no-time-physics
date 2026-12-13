from audit import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ink='#142D41';blue='#157B85';red='#B34623';gray='#6C7B8D'
plt.rcParams.update({'font.size':11,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#9AABB8'})
fig=plt.figure(figsize=(12,7.8),facecolor='#f7f9fc')
gs=fig.add_gridspec(2,2,left=.104,right=.96,top=.82,bottom=.115,hspace=.62,wspace=.35)
a,b,c,d=[fig.add_subplot(g) for g in gs]
fig.text(.05,.934,'Can a clock keep its force and still be read?',weight='bold',fontsize=22)
fig.text(.05,.886,'LAW-0111     /     Simulated two-rail clocks, a shared elastic field and two nine-level analyzers',color=gray,fontsize=12)
def title(ax,t):ax.set_title(t,loc='left',fontweight='bold',fontsize=13,pad=11)
title(a,'A    The same port has little leverage')
p=np.linspace(0,1,400);v=np.sqrt(1-p*p)
a.plot(p,v,color=red,lw=2.5,label='Same port Z')
a.plot(p,p,color=blue,lw=2.5,label='Extra port X')
a.set(xlabel='Diagonal force / bare force',ylabel='Transition ceiling',xlim=(0,1.02),ylim=(0,1.04))
a.scatter([1,1],[0,1],color=[red,blue],s=38,zorder=5,clip_on=False)
a.text(.1,.77,'Z',color=red,weight='bold');a.text(.2,.1,'X',color=blue,weight='bold')
a.annotate('Tested near 1',(.996,.93),(.49,.95),arrowprops={'arrowstyle':'->','color':gray},color=gray)
title(b,'B    One pulse budget, different signals')
names=['Shared','−0.10 rad','Gap law','Split','Blind']
vals=[S(row('controls',filtered=0,rule=t)) for t in ('active','-0.1','gap','split','blind')]
b.barh(range(5),vals,color=[blue,red,gray,gray,gray],height=.62)
b.set_yticks(range(5),names);b.invert_yaxis();b.set_xlim(0,2.68)
b.axvline(2.2,color=ink,ls='--',lw=1)
for j,t in enumerate(vals):b.text(t+.04,j,'%.3f'%t,va='center',fontsize=10)
b.set_xlabel('CHSH score S   •   target above 2.2')
title(c,'C    Proper timing changes orbital loss')
policies=['equal','baseline','swapped']
vals=[row('window',steps=256,policy=p,dephased=0) for p in policies]
for j,(z,name) in enumerate(zip(vals,['Equal proper','Lapse scaled','Swapped'])):
    t=float(z['latest']);l=1e5*leak(z)
    c.scatter(t,l,s=64,color=blue if j==1 else red)
    c.annotate(name,(t,l),xytext=(8,5) if j<2 else (-62,6),textcoords='offset points',fontsize=10)
c.axhline(10,color=gray,ls='--');c.axvline(float(z['earliest']),color=gray,ls=':')
c.fill_between([7.35,float(z['earliest'])],0,10,color=blue,alpha=.09)
c.set(xlim=(7.35,9.56),ylim=(0,27),xlabel='Latest finish in exterior units',ylabel='Worst loss per 100,000')
title(d,'D    Matched energy, different readings')
for s,colour,label in [(-1,blue,'Outward'),(1,red,'Inward')]:
    z=get('radial',L=1024,sign=s)
    t=[float(q['t']) for q in z]
    d.plot(t,[1000*float(q['shiftA']) for q in z],color=colour,label=label,lw=2.4)
d.plot(t,[1000*float(q['shiftB']) for q in z],color=gray,lw=2,ls='--',label='Outer, both')
d.legend(frameon=False,fontsize=9)
d.set(xlabel='Exterior time in radial model',ylabel='Clock shift × 1,000')
fig.text(.05,.032,'C   Dashed line marks the loss limit. Dotted line marks the first reference signal.      D   Separate classical gravity calculation.',fontsize=10,color=gray)
fig.savefig('summary.png',dpi=140)
