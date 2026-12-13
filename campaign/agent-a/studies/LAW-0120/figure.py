import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from stations import *
with open('reuse.csv') as f:
    r=[x for x in csv.DictReader(f) if x['kind']=='sine' and float(x['gap'])==1]
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.3),layout='constrained')
for D,col in [(8,'#25578e'),(6,'#00766c'),(4,'#b14129')]:
    data=[x for x in r if int(x['D'])==D]
    l=[int(x['prior']) for x in data]
    a.plot(l,[float(x['success']) for x in data],'-o',lw=2.3,ms=5,color=col,label=f'{D} levels')
a.axhline(.5,ls='--',color='#606773',zorder=0)
a.set(xlabel='Earlier signal pairs',ylabel='Probability of a correct forecast',ylim=(.45,1.02),xticks=range(9))
a.yaxis.set_major_formatter(PercentFormatter(1))
a.set_title('A   Reuse without a reset',loc='left',weight='bold')
a.legend(frameon=False,loc='upper right')
data=[x for x in r if int(x['D'])==4]
b.bar(range(5),[float(x['gain']) for x in data],color='#97cabb',width=.62,label='Stored energy / gap')
b.plot(range(5),[float(x['visibility']) for x in data],'-o',lw=2.5,color='#b14129',label='Forecast correlation')
b.set(xlabel='Earlier signal pairs',ylabel='Dimensionless value',ylim=(-.05,1.05),xticks=range(5))
b.legend(frameon=False)
b.set_title('B   Energy and information at four levels',loc='left',weight='bold')
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.2)
    ax.set_axisbelow(True)
fig.savefig('prediction.png',dpi=145)
