import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

matplotlib.rcParams['svg.hashsalt']='LAW-0009'
with open('scores.csv') as f:
    rows=list(csv.DictReader(f))
fig,axes=plt.subplots(2,1,figsize=(7.1,5.1),sharex=True,layout='constrained')
for ax,rep in zip(axes,('fundamental','adjoint'),strict=True):
    a=[r for r in rows if r['representation']==rep and r['model']=='memory']
    b=[r for r in rows if r['representation']==rep and r['model']=='fresh']
    x=list(range(len(a)))
    ax.plot(x,[float(r['forecast']) for r in a],'o',mfc='none',ms=9,color='#216659',label='Retained center sign')
    ax.plot(x,[float(r['forecast']) for r in b],'+',ms=9,color='#aa511b',label='Fresh sign')
    ax.errorbar([v+.08 for v in x],[float(r['observed_dark_per_issue']) for r in a],
                yerr=[float(r['predictive_se']) for r in a],fmt='.',color='#202328',label='Simulation ± 1 SE')
    ax.set_ylabel(rep.capitalize()+' dark / issued')
axes[0].legend(fontsize=8)
axes[-1].set_xticks(x,[r['case'] for r in a])
fig.savefig('figure.svg',metadata={'Date':None})
