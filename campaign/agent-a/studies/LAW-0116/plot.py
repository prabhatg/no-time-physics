from kernel import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold',
                     'axes.edgecolor':'#a6b3bc','axes.labelcolor':'#253854','text.color':'#182e48',
                     'xtick.color':'#405671','ytick.color':'#405671','legend.frameon':False})
blue='#145b9c';red='#bc4928';green='#007768';gray='#6c7788'
fig,axes=plt.subplots(2,2,figsize=(11.8,8))
fig.subplots_adjust(left=.09,bottom=.105,right=.97,top=.82,wspace=.30,hspace=.55)
fig.text(.055,.936,'What can radiation tell us about force?',fontsize=21,weight='bold')
fig.text(.055,.888,'LAW-0116     /     Linear response in model units     /     All curves are calculations',fontsize=11,color=gray)
a,b,c,d=axes.flat
def vals(rs,key):return np.array([float(x[key]) for x in rs])
for ax in axes.flat:
    ax.grid(axis='y',lw=.6,color='#d5dfe6');ax.set_axisbelow(True)
a.set_title('A    Force between two sources',loc='left',pad=10)
w=np.linspace(0,.82,150)
for dist,color in [(4,blue),(5,red)]:
    rs=[r for r in data('cross') if r['K']=='288' and int(r['D'])==dist]
    a.plot(w,[realspace(x,dist).real for x in w],c=color,label='D = '+str(dist)+'   delayed')
    a.plot(vals(rs,'w'),vals(rs,'real'),'o',c=color,mfc='white',mew=1.7)
a.scatter([],[],facecolor='white',edgecolor=gray,label='Pair spectrum')
a.legend(fontsize=9,loc='upper left');a.set(xlabel='Angular frequency',ylabel='Real response / m²',xlim=(0,.84))
b.set_title('B    Two hidden modes, one calibration',loc='left',pad=10)
from motion import hidden
w=np.linspace(.34,.62,150)
b.fill_between(w,.01*(w/.4)**4,hidden(w*w,1.2),color='#eadcd2',label='Allowed band')
for p,color in [(1.2,red),(3.,blue)]:
    b.plot(w,hidden(w*w,p),c=color,label='Pole at '+str(p))
    b.plot([.4,.6],[hidden(.16,p),hidden(.36,p)],'o',c=color,ms=5)
b.legend(fontsize=9,loc='upper left')
b.set(xlabel='Angular frequency',ylabel='Added response / m²',xticks=[.35,.4,.45,.5,.55,.6])
c.set_title('C    Difference after equal-energy release',loc='left',pad=10)
r,s=[[v for v in data('history') if float(v['pole'])==p] for p in (1.2,3.)]
c.plot(vals(r,'time'),1e9*(vals(r,'hub')-vals(s,'hub')),c=green,lw=1.8)
c.set(xlabel='Elapsed coordinate time',ylabel='Hub difference  (× 10⁻⁹)',xlim=(0,60),ylim=(-1.05,1.05))
d.set_title('D    Quantum test with sign records',loc='left',pad=10)
d.axhline(0,c=gray,lw=.8)
for model,color,lab,mark in [('vacuumPorts',blue,'Field only','o'),('workStores',red,'With leakage','x'),('noiseOnly',gray,'Local noise','s')]:
    r=[v for v in data('records') if v['D']=='4.0' and v['thermal']=='0.0' and v['ref']=='3' and v['model']==model]
    d.plot(range(5),vals(r,'minPT'),marker=mark,c=color,label=lab,ls='--' if model=='workStores' else '-',ms=6,mfc='white',mew=1.4)
d.set(xticks=range(5),xticklabels=['1','4','16','64','256'],ylabel='Minimum PT eigenvalue',xlabel='Pulse duration at D = 4',ylim=(-.37,.32))
d.text(.0,-.275,'Negative values\nwitness entanglement',fontsize=9,color=green)
d.legend(loc='upper right',fontsize=9)
plt.savefig('summary.png',dpi=150)
