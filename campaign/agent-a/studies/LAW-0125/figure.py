import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as pp
import csv
import numpy as np
from rail import uniform,spectrum,path
with open('counts.csv') as f:rows=list(csv.DictReader(f))[:10]
fig,(a,b)=pp.subplots(1,2,figsize=(10.8,4.05),layout='constrained')
for col,c,lab,sty in [('motorCopy','#14715c','Independent forecasts','o-'),('motorPairMin','#bc5428','Pairwise minimum','s-'),('motorBlind','#254c78','Blind choice','D--')]:
    a.plot([int(r['r']) for r in rows],[100*float(r[col]) for r in rows],sty,color=c,lw=1.8,ms=4,label=lab)
a.set(xticks=range(2,21,2),ylim=(10,50),title='What calibration guarantees',xlabel='Number of forecasts',ylabel='Dephased motor occupation (%)')
a.legend(frameon=False,loc='upper left',fontsize=9)
T=np.linspace(0,120,601)
for label,n,c in [('Uniform','uniform','#14715c'),('Weak central link','weak','#254c78'),('Alternating links','dimer','#bc5428')]:
    E,X=spectrum(*path(25,n))
    U=(X[25:]*X[0])@np.exp(-1j*E[:,None]*T)
    b.plot(T,100*(abs(U)**2).sum(axis=0),color=c,label=label,lw=1.55)
b.axhline(50,color='#75808b',linestyle=':',lw=1)
b.set(title='Same long-run weight, different delays',xlabel='Diagnostic parameter Jt / ℏ',ylabel='Motor occupation if eligible (%)',ylim=(-3,103),xlim=(0,120))
b.legend(frameon=False,loc='upper right',fontsize=9)
for ax in [a,b]:
    ax.spines[['right','top']].set_visible(False)
    ax.grid(axis='y',alpha=.18)
fig.savefig('motor.png',dpi=145)
