import csv
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
def rows(f):
    with open(f+'.csv') as r:return list(csv.DictReader(r))
fig,(a,b)=plt.subplots(1,2,figsize=(10.4,4),layout='constrained')
for g,color,style in [('1','#317c62','o-'),('3/2','#b87510','s-'),('2','#245481','D-')]:
    data=[r for r in rows('sizes') if r['g']==g]
    a.semilogy([int(r['m'])+int(r['n']) for r in data],[float(r['dephasedRight']) for r in data],
               style,c=color,label='g = '+g,markersize=5)
a.set(xlabel='Exchange modes (both banks)',ylabel='Dephased weight in R',title='Resonance can suppress action')
a.legend(frameon=False,loc='lower left')
a.grid(axis='y',alpha=.2)
work=rows('work')
cases=work[:4]+[work[-2],work[-1]]
vals=[float(r['workDelta']) for r in cases]
b.barh(range(6),vals,color=['#b45031' if v<0 else '#317c62' for v in vals],height=.64)
for i,v in enumerate(vals):
    b.text(v+.007*(1 if v>0 else -1),i,f'{v:+.3f}',ha='left' if v>0 else 'right',va='center',fontsize=9)
b.axvline(0,color='#344252',lw=.8)
b.set(yticks=range(6),yticklabels=['1 forecast','2 independent','3 independent','4 independent','4 pairwise · floor','4 correlated'],xlabel='Change in load ergotropy / J',title='Higher mean energy can hide a loss',xlim=(-.346,.183))
b.invert_yaxis()
for ax in (a,b):ax.spines[['right','top']].set_visible(False)
fig.savefig('reader.png',dpi=145)
