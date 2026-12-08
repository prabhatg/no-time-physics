"""Plot the preregistered physical error for each nonzero speed."""
import csv,sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
matplotlib.rcParams['svg.hashsalt']='turnaround-T64'
with Path(__file__).with_name('convergence.csv').open() as f:scores=list(csv.DictReader(f))
fig,axs=plt.subplots(1,2,figsize=(8.5,3.9),sharey=True,layout='constrained')
for ax,speed in zip(axs,[.4,.6]):
    for turn,color in [('sudden','#a33e18'),('steered','#155e96')]:
        row=next(r for r in scores if float(r['speed'])==speed and r['turn']==turn)
        ax.plot([1,2,4,8],[float(row['error_f'+str(j)]) for j in [1,2,4,8]],'o-',color=color,label=turn.capitalize())
    ax.set(xscale='log',yscale='log',xlabel='Refinement factor',title=f'Speed {speed:g} sites per layer',xticks=[1,2,4,8],xticklabels=['1','2','4','8'])
    ax.axhline(.01,ls='--',lw=1,color='#666',label='Registered threshold')
    ax.grid(axis='y',alpha=.18)
axs[0].set_ylabel('Complex coherence error')
axs[1].legend(loc='lower left',fontsize=8)
fig.suptitle('A local band-preserving turn restores convergence',fontsize=14)
fig.savefig(sys.argv[1],metadata={'Date':None})
