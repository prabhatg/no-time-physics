"""Generate the four measured slopes and the forecast sensitivity box as a standalone SVG."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent
f=json.loads((root/'forecast.json').read_text())
s=json.loads((root/'score.json').read_text())
x=np.arange(1,5)
box=np.array(f['nonlinear_outer_boxes']['2'])
mu=np.array(f['central'])
with plt.rc_context({'svg.hashsalt':'LAW-0023', 'font.family':'DejaVu Sans'}):
    fig,ax=plt.subplots(figsize=(6.6,3.6),layout='constrained')
    ax.axhline(0,color='#555555',linestyle='--',label='Complete dephasing')
    ax.errorbar(x-.08,mu,yerr=np.stack([mu-box[:,0],box[:,1]-mu]),fmt='s',capsize=5,label='Threshold forecast and sensitivity range',color='#a25b00')
    ax.errorbar(x+.08,s['observed'],yerr=s['diagonal_marginal_observation_se'],fmt='o',capsize=4,label='LHCb fitted slope (one standard error)',color='#155d82')
    ax.set_xticks(x)
    ax.set_xlabel('Final-state phase-space bin')
    ax.set_ylabel('Normalized interference slope (×10⁻³)')
    ax.grid(axis='y',alpha=.2)
    ax.legend(loc='best',fontsize=8)
    fig.savefig(root/'figure.svg',metadata={'Date':None})
