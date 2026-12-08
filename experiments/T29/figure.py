"""Ramsey beat and visibility from the measured four-outcome data."""
from pathlib import Path
import argparse,csv,numpy as np
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'svg.hashsalt':'T29-Ramsey'})
import matplotlib.pyplot as plt

def run(source,lock,out):
    load=lambda f:list(csv.DictReader(f.open()))
    r=load(source/'readout.csv');ray=load(lock/'ray_forecasts.csv')
    fig,(a,b)=plt.subplots(1,2,figsize=(9.6,3.7),constrained_layout=True)
    rows=[t for t in r if t['case']=='matched_+0.8_w80' and t['receiver']=='local']
    pred=[t for t in ray if t['case']=='matched_+0.8_w80']
    a.plot([int(t['n']) for t in rows],[-float(t['F_im']) for t in rows],'-',lw=1.8,color='#00675f',label='Measured local Ramsey')
    a.plot([int(t['n']) for t in pred],[-float(t['rest_continuum_im']) for t in pred],'--',lw=1.4,color='#9c5527',label='Rest-based continuum')
    a.set(title='Shared central speed 0.8, W = 80',xlabel='Graph front',ylabel='Signed conditional Y contrast',ylim=(-1.13,1.17))
    a.legend(frameon=False,loc='lower left',fontsize=8)
    for key,style,color,label in [('local','-','#00675f','One selected site'),('pooled','--','#9c5527','All sites pooled')]:
        rows=[t for t in r if t['case']=='common_k_w12' and t['receiver']==key]
        b.plot([int(t['n']) for t in rows],[float(t['visibility']) for t in rows],style,lw=1.8,color=color,label=label)
    b.set(title='Equal carrier momentum, W = 12',xlabel='Graph front',ylabel='Ramsey visibility',ylim=(0,1.1))
    b.legend(frameon=False,loc='lower left',fontsize=8)
    for axis in (a,b):axis.spines[['top','right']].set_visible(False)
    fig.savefig(out,metadata={'Date':None});plt.close(fig)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path,required=True);p.add_argument('--lock-dir',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    x=p.parse_args();run(x.data,x.lock_dir,x.out)
