from pathlib import Path
import json, argparse
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

parser=argparse.ArgumentParser()
parser.add_argument('score',type=Path)
parser.add_argument('output',type=Path)
args=parser.parse_args()
score=json.loads(args.score.read_text())
names=['Mid shell','Shell mixture','Mercury']
fig,axes=plt.subplots(1,2,figsize=(8.5,3.5),sharex=False, constrained_layout=True)
for index,(ax,title) in enumerate(zip(axes,['Linear field','Curved field'])):
    segment=slice(index*3,index*3+3)
    obs=np.asarray(score['odd_measured_rad'])[segment]
    pred=np.asarray(score['odd_forecast_rad'])[segment]
    cov=np.asarray(score['combined_covariance'])
    sigma=np.sqrt(np.diag(cov))[segment]
    y=np.arange(3)
    ax.scatter(pred,y-0.10,marker='D',s=36,color='#335582',label='Forecast')
    ax.errorbar(obs,y+0.10,xerr=2.576*sigma,fmt='o',color='#a34a33',capsize=4,label='Readout and combined 99% range')
    ax.set_title(title)
    ax.set_xlabel('Signed odd phase (rad)')
    ax.set_yticks(y,labels=names)
    ax.set_ylim(2.5,-.5)
    ax.axvline(0,lw=.7,color='0.55')
    ax.grid(axis='x',alpha=.22)
    ax.spines[['top','right']].set_visible(False)
fig.legend(*axes[1].get_legend_handles_labels(),loc='outside lower center',ncol=2,frameon=False)
fig.savefig(args.output,dpi=160,metadata={'Software':'Matplotlib'})
