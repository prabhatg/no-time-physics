from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from io_study import read
def main(out):
    plt.rcParams.update({'svg.hashsalt':'T32-autonomous','font.size':9})
    rows=read(out/'source_ledger.csv');m=read(out/'measurements.csv')
    fig,(a,b)=plt.subplots(1,2,figsize=(9,3.5),constrained_layout=True)
    labels=['slow_monitor','normal','fast_monitor','reverse','cut'];xx=np.arange(5)
    for j,site in enumerate((3,6,9)):
        y=[float(next(r['delta_energy'] for r in rows if r['case']==k and int(r['site'])==site)) for k in labels]
        a.bar(xx+(j-1)*.23,y,width=.22,label=f'Site {site}',color=('#32696f','#ad7b48','#5c719c')[j])
    for key,color,marker,name in [('measured_weak','#32696f','o','Site 9 spin'),('waiting_rival','#ae6941','x','Waiting only')]:
        b.plot(xx,[float(next(r[key] for r in m if r['case']==k)) for k in labels],marker,ms=7,color=color,label=name)
    for ax in (a,b):
        ax.set_xticks(xx,['Slow','Normal','Fast','Reverse','Cut'],rotation=18);ax.axhline(0,color='#a8afad',lw=.7);ax.legend(frameon=False,fontsize=8)
        ax.spines[['top','right']].set_visible(False)
    a.set_ylabel('Captured minus initial energy');b.set_ylabel('Weak reading (ℏ/J)')
    fig.savefig(out/'figure.svg',metadata={'Date':None});plt.close(fig)
if __name__=='__main__':main(Path(sys.argv[1]))
