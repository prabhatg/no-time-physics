from pathlib import Path
import argparse,csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams.update({'svg.hashsalt':'T22-feedback','font.family':'DejaVu Sans','font.size':9})
import matplotlib.pyplot as plt

def draw(source,out):
    with source.open() as f:
        rows=[r for r in csv.DictReader(f) if r['topology']=='loop']
    fig,axes=plt.subplots(1,3,figsize=(10,3.6),constrained_layout=True,sharey=True)
    for ax,q,label in zip(axes,['T','Q_A','Q_B'],['Right-lead flux','Signed A quadrature','Signed B quadrature']):
        for i,r in enumerate(rows):
            val=float(r[q]);fwd=val+float(r['forward_error_'+q]);pos=5-i
            ax.plot([val,fwd],[pos,pos],color='#a7b5bc',zorder=1,lw=2)
            ax.scatter(val,pos,s=29,color='#06675e',zorder=2,label='All returns' if i==0 else None)
            ax.scatter(fwd,pos,s=34,marker='x',color='#a25220',zorder=3,label='Forward only' if i==0 else None)
        ax.axhline(2.5,color='#c3c9c9',lw=.8,ls='--')
        ax.set(xlim=(0,1),xticks=[0,.25,.5,.75,1],title=label)
        ax.spines[['top','right','left']].set_visible(False)
        ax.set_axisbelow(True);ax.grid(axis='x',color='#eff1f0')
    names=[r['arms'].replace('|',' / ') for r in rows]
    axes[0].set_yticks(list(reversed(range(6))),labels=names)
    axes[0].set_ylabel('Arms at k = π/3 (top) and atan2(4,3) (bottom)')
    axes[0].legend(frameon=False,loc='upper left',fontsize=8,bbox_to_anchor=(0,-.09),ncol=2)
    fig.savefig(out,metadata={'Date':None});plt.close(fig)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();draw(a.data/'scored.csv',a.out)
