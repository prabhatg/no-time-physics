"""Plot the two registered all-issued measurements and rivals."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'svg.hashsalt':'law0024-recurrence', 'font.size':9,
                     'axes.spines.top':False, 'axes.spines.right':False,'font.family':'DejaVu Sans'})
f=json.loads(Path('forecast.json').read_text())
s=json.loads(Path('score.json').read_text())
fig,axes=plt.subplots(1,2,figsize=(9,3.6),layout='constrained')
for n,ax in zip([1,2],axes):
    args=[('recurrent','Recurrence','#245aa2','o',-.13),
          ('gaussian','Pooled Gaussian','#ad452b','s',.13)]
    for model,title,color,symbol,off in args:
        fc=f[model]
        ids=[fc['labels'].index(f'spin/{r}/{n}/X/signed') for r in ('I','II','M')]
        ax.errorbar(np.arange(3)+off,np.array(fc['expectation'])[ids],
             yerr=np.sqrt(np.diag(fc['covariance'])[ids]),color=color,fmt=symbol,
             markersize=5,capsize=3,ls='none',label=title)
    obs=[s['observed'][f'spin/{r}/{n}/X/signed'] for r in ('I','II','M')]
    ax.scatter(np.arange(3),obs,color='#1f252b',marker='x',s=50,label='Held spin',zorder=4)
    ax.set_xticks(range(3),['Pure I','Pure II','Mixture M'])
    ax.set_xlim(-.40,2.40)
    ax.set_title(['Fundamental','Second harmonic'][n-1],loc='left',weight='bold')
    ax.grid(axis='y',alpha=.22)
    if n==1:
        ax.axhline(0,lw=.8,color='#989a9c')
        ax.set_ylabel('Signed X per issued spin')
axes[0].legend(loc='lower left',frameon=False,fontsize=8)
fig.savefig('figure.svg',metadata={'Date':None})
