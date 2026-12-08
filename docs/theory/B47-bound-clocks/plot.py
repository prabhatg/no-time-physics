import csv
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['svg.hashsalt']='two-clock-comparison'
import matplotlib.pyplot as plt
with open('scores.csv') as f:rows=list(csv.DictReader(f))
fig,ax=plt.subplots(figsize=(7.6,3.2),layout='constrained')
symbols={'isotropic':'o','deformed':'s'}
cases=sorted({(r['route'],int(r['receipt'])) for r in rows if int(r['receipt'])!=0})
for world,mark in symbols.items():
    rs=[r for r in rows if r['reading']=='bound' and r['world']==r['candidate']==world and int(r['receipt'])>0]
    ax.plot([cases.index((r['route'],int(r['receipt']))) for r in rs],[float(r['complex_error']) for r in rs],ls='none',marker=mark,fillstyle='none' if world=='deformed' else 'full',markersize=7,label=world)
ax.axhline(.01,ls='--',lw=1.2,color='black',label='registered tolerance')
ax.set_xticks(range(len(cases)),[f'{r}\n{k}' for r,k in cases])
ax.set(ylabel='Absolute complex-amplitude error',xlabel='Held route and detector receipt',ylim=(0,.0136))
ax.legend(loc='lower right',frameon=False);ax.spines[['right','top']].set_visible(False)
fig.savefig('figure.svg',metadata={'Date':None,'Creator':'two-clock-comparison'})
