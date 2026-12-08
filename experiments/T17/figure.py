"""Two panels showing the frozen forecasts and errors on the marked apparatus."""
from pathlib import Path
import argparse
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams.update({'svg.hashsalt':'T17-marker-v1','font.family':'DejaVu Sans','font.size':9})
import matplotlib.pyplot as plt

def figure(root, output):
    with (root/'outcomes.csv').open() as f:
        data=list(csv.DictReader(f))
    actual=[float(row['Q_B_active']) for row in data]
    fig,(ax,bx)=plt.subplots(1,2,figsize=(9.1,3.7),constrained_layout=True)
    lower,upper=-.095,.25
    ax.plot([lower,upper],[lower,upper],lw=.8,color='#73777b',label='Exact forecast')
    methods=[('active_unread','#87949e','A readings'),('active_joint','#1e5b8d','A + register readings')]
    for key,color,label in methods:
        ax.scatter(actual,[float(row[key+'_forecast']) for row in data],s=21,alpha=.84,
                   color=color,marker='o' if key=='active_joint' else 'x',label=label)
    ax.set(xlim=(lower,upper),ylim=(lower,upper),xlabel='Measured signed B phase',ylabel='Frozen forecast',title='24 held-out settings')
    ax.legend(frameon=False,fontsize=8,loc='upper left')
    families=sorted({row['family'] for row in data})
    pos=np.arange(len(families))
    for j,(key,color,label) in enumerate(methods):
        values=[np.mean([abs(float(row[key+'_error'])) for row in data if row['family']==family]) for family in families]
        bx.bar(pos+(j-.5)*.35,values,width=.34,color=color)
    bx.axhline(.05,lw=.8,ls='--',color='#965132',label='Overall MAE threshold')
    bx.legend(frameon=False,loc='upper left',fontsize=8)
    bx.set(ylabel='Mean absolute B-phase error',xlabel='Held-out arm family',title='Same marked apparatus',ylim=(0,.116))
    bx.set_xticks(pos,labels=[f'{f[0]}, {f[1]}' for f in families])
    for axis in (ax,bx):
        axis.spines[['top','right']].set_visible(False)
    fig.savefig(output,metadata={'Date':None})
    plt.close(fig)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    args=p.parse_args();figure(args.data,args.out)
