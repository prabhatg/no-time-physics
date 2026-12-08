import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'svg.hashsalt':'B40-coherent-echo','font.family':'DejaVu Sans','font.size':10})
rows=list(csv.DictReader(open('clock-scores.csv')))
fig,ax=plt.subplots(figsize=(7.7,3.65),layout='constrained')
labels=['4 modules\nencounter','4 modules\nindependent','5 modules\nencounter','5 modules\nindependent']
for j,(method,color,label) in enumerate([('pair','#9c5734','Two-module records'),('electrical','#1e726d','With electrical echo')]):
    vals=[float(r['max_bin_error']) for r in rows if r['model']==method];x=np.arange(4)+(j-.5)*.34
    ax.bar(x,vals,.32,color=color,label=label)
    for xc,val in zip(x,vals):ax.text(xc,val+.008,'<10⁻¹²' if val<1e-12 else f'{val:.4f}',ha='center',fontsize=8)
ax.set(xticks=range(4),xticklabels=labels,ylabel='Worst eligible complex error',ylim=(0,.405))
ax.axhline(.01,color='#45545a',ls='--',lw=1,label='Registered 0.01 limit')
ax.spines[['right','top']].set_visible(False);ax.legend(loc='upper left',fontsize=8,frameon=False)
fig.savefig('figure.svg',metadata={'Date':None})
