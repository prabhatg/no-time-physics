"""Weak-limit convergence and capture accounting for the same narrow resonant packet."""
import argparse,csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'svg.hashsalt':'T27-independent-clocks'})
import matplotlib.pyplot as plt
import numpy as np


def draw(root,out):
    get=lambda n:list(csv.DictReader((root/(n+'.csv')).open()))
    selected=[r for r in get('strengths') if r['case']=='resonant_narrow']
    tau=float(next(r for r in get('predictions') if r['case']=='resonant_narrow')['dwell'])
    def v(key):return np.array([float(r[key]) for r in selected])
    fig,(a,b)=plt.subplots(1,2,figsize=(9.4,3.7),constrained_layout=True)
    a.axhline(tau,color='#484b4d',ls=':',lw=1.4,label='Unclocked dwell')
    a.plot(v('s'),v('spin_pooled'),'-o',color='#006c62',ms=4,label='Coherent spin')
    a.plot(v('s'),v('jump_pooled'),'--s',color='#a04e20',ms=3,label='Irreversible capture')
    a.set(xscale='log',xlabel='Calibrated coupling s (J = ℏ = 1)',ylabel='Pooled reading (ℏ/J)',title='Narrow resonant packet')
    a.legend(frameon=False,fontsize=8,loc='lower left')
    labels=['Unclocked','Counter rate 1/16','Counter rate 1/4']
    cases=[selected[0],next(r for r in selected if float(r['s'])==1/16),selected[0]]
    x=np.arange(3);bottom=np.zeros(3)
    for name,field,base,color in [('Transmit','Pcap_T','P0_T','#447e99'),('Reflect','Pcap_R','P0_R','#ae6a45'),
                                 ('Capture','capture',None,'#557652')]:
        arr=np.array([float(cases[0][base]) if base else 0.,float(cases[1][field]),float(cases[2][field])])
        b.bar(x,arr,bottom=bottom,width=.62,color=color,label=name);bottom+=arr
    b.set(xticks=x,xticklabels=labels,ylim=(0,1.22),ylabel='Fraction of all launches',title='Three mutually exclusive exits')
    b.legend(frameon=False,ncol=3,loc='upper left',fontsize=8)
    for ax in (a,b):ax.spines[['right','top']].set_visible(False)
    fig.savefig(out,metadata={'Date':None});plt.close(fig)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    x=p.parse_args();draw(x.data,x.out)
