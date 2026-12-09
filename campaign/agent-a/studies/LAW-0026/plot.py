"""Render the LAW-0026 primary regions and late/late spin from the pinned forecast and score."""
import argparse
import json
import subprocess
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from replay import A, A_PATH

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('repo', type=Path)
p.add_argument('--score', type=Path, default=Path(__file__).with_name('score.json'))
p.add_argument('--out', type=Path, default=Path(__file__).with_name('law0026-results.png'))
args = p.parse_args()
f = json.loads(subprocess.check_output(['git','-C',str(args.repo),'show',A+':'+A_PATH+'forecast.json']))
s = json.loads(args.score.read_bytes())
models = list(s['model_scores'])
labels = ['0', '0.10', '0.20', '0.35', '0.50', 'Factorized', 'Last record']
pos = np.arange(len(models))[::-1]
fg, axs = plt.subplots(1, 2, figsize=(10, 4.5), layout='constrained', gridspec_kw={'width_ratios':[1,1.15]})
colors = ['#146363' if s['model_scores'][k]['primary_in_region'] else '#ac4926' for k in models]
for ax in axs:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='x', color='#d9dddd', lw=.6)
    ax.set_axisbelow(True)
    ax.set_yticks(pos, labels)
    ax.set_ylim(-.7,6.7)
for y,k,c in zip(pos,models,colors):
    row = s['model_scores'][k]
    axs[0].scatter(row['primary_Q'], y, color=c, s=35, zorder=3)
    axs[0].annotate(f"{row['primary_Q']:,.1f}", (row['primary_Q'],y), xytext=(5,0),textcoords='offset points',va='center',fontsize=8)
axs[0].axvline(s['model_scores']['q0']['primary_threshold'], color='#48545d',lw=1.2,ls='--',label='Joint 99% threshold')
axs[0].set_xscale('log'); axs[0].set_xlim(7,2e5)
axs[0].set_xlabel('Joint statistic Q (log scale)'); axs[0].set_title('Full 13-coordinate forecast',loc='left',fontweight='bold',fontsize=12)
axs[0].legend(frameon=False,fontsize=8,loc='upper right')
spin_idx = f['labels'].index('spin_late_late')
for y,k,c in zip(pos,models,colors):
    m = f['models'][k]
    axs[1].errorbar(m['mean'][spin_idx], y, xerr=np.sqrt(m['cov'][spin_idx][spin_idx]),fmt='o',color=c,capsize=3,lw=1.5,ms=4.5)
axs[1].axvline(s['observations']['spin_late_late'],color='#233854',lw=1.6,ls='--',label='Held spin reading')
axs[1].set_xlabel('Late/late signed spin per issued preparation'); axs[1].set_title('Spin forecast, marginal ±1 SD',loc='left',fontweight='bold',fontsize=12)
axs[1].tick_params(axis='y',labelleft=False)
axs[1].legend(frameon=False,fontsize=8,loc='lower right')
fg.suptitle('LAW-0026  ·  Linked timing records and spin',fontsize=15,fontweight='bold')
fg.savefig(args.out,dpi=180,metadata={'Software':'Matplotlib'})
