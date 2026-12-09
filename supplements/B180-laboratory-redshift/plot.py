from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
r=json.loads((p/'scores.json').read_text())
plt.rcParams.update({'svg.hashsalt':'tower-height-2026','svg.fonttype':'none','font.size':11})
fig,ax=plt.subplots(figsize=(7.8,2.8),layout='constrained')
for i,(m,s) in enumerate(zip(r['k_observed'],r['k_sd'])):
    ax.errorbar(m,1-i,xerr=1.96*s,fmt='o',capsize=5,color='#134a75')
ax.axvline(r['k_tower'],color='#7e4525',label='Tower calibration')
ax.scatter([.5],[1],marker='D',facecolors='none',edgecolors='#98700a',s=65,label='Half response for aluminum')
ax.set_yticks([0,1],['Strontium gradient','Elevated aluminum ion'])
ax.set_ylim(-.6,1.6)
ax.set_xlabel('Frequency response / geodetic prediction (95% marginal intervals)')
ax.legend(loc='lower right',fontsize=8)
ax.grid(axis='x',alpha=.2)
fig.savefig(p/'figure.svg',metadata={'Date':None})
