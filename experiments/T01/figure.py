"""Conditioned port readings and their spin difference for the frozen parameter sets."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

a=list(csv.DictReader(Path('scores.csv').open()))
fig,axes=plt.subplots(1,2,figsize=(8.1,3.25),layout='constrained')
for p,col in [('reference','#235a87'),('held','#a84a19')]:
    vals=[r for r in a if r['packet']==p and r['model']=='local']
    gaps=[float(r['gap']) for r in vals]
    axes[0].plot(gaps,[float(r['witness']) for r in vals],marker='o',color=col,label=p.capitalize())
axes[0].axhline(0,ls='--',color='#444',label='Single interval')
axes[0].set(xlabel='Clock splitting Δ (model units)',ylabel='Bright-port probability difference',ylim=(-.74,.06))
axes[0].legend(frameon=False,fontsize=8)
vals=[r for r in a if r['packet']=='held' and float(r['gap'])==4]
for i,(label,key,color) in enumerate([('Clock +z','bright_given_plus','#23786a'),('Clock −z','bright_given_minus','#705493')]):
    axes[1].bar([j+(i-.5)*.31 for j in range(2)],[float(r[key]) for r in vals],width=.3,color=color,label=label)
axes[1].set(xticks=[0,1],xticklabels=['Local dynamics','Single interval'],ylabel='Bright-port probability',ylim=(0,1.05),title='Held-out packet at Δ = 4')
axes[1].legend(frameon=False,fontsize=8)
for ax in axes:
    ax.spines[['right','top']].set_visible(False)
    ax.grid(axis='y',alpha=.14)
fig.savefig('T01_port_witness.png',dpi=170)
