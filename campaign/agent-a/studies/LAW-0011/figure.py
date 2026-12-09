import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

matplotlib.rcParams['svg.hashsalt']='LAW-0011'
f=json.loads(Path('forecasts.json').read_text())
s=json.loads(Path('score.json').read_text())
fig,ax=plt.subplots(figsize=(6.8,2.8),layout='constrained')
ax.errorbar(s['authors_ratio'],2,xerr=.08,fmt='o',color='#263743',label='Published ± 1 SE')
for i,(k,name) in enumerate([('spin_sector','Hyperfine selection'),('electron_count','Electron count')]):
    c=f['ec'][k]
    l,h=c['ratio_envelope']
    ax.errorbar(c['ratio'],1-i,xerr=[[c['ratio']-l],[h-c['ratio']]],fmt='s',color='#18785c',
                capsize=4,label='Atomic-overlap sensitivity' if i==0 else None)
ax.set_yticks([2,1,0],['Storage ring','Hyperfine selection','Electron count'])
ax.set_xlabel('Hydrogen-like / helium-like electron-capture rate')
ax.set_xlim(.35,1.75)
fig.savefig('figure.svg',metadata={'Date':None})
