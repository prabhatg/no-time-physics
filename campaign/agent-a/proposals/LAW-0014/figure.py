import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

matplotlib.rcParams['svg.hashsalt']='LAW-0014'
cfg=json.loads(Path('settings.json').read_text())
plan=json.loads(Path('planning.json').read_text())
x=[i*100000 for i in range(26)]
fig,ax=plt.subplots(figsize=(6.2,3),layout='constrained')
for name,color,label in [('ground','#3c536e','Ground state'),('excited','#ba582a','564.117 keV')]:
    b=plan['branches'][name]
    target=cfg['branches'][name]['required_neff']
    ax.plot(x,[v/cfg['parents_issued_example']*b['effective_issues']/target for v in x],color=color,label=label)
ax.axhline(1,color='0.35',ls='--',label='Required effective exposure')
ax.set(xlabel='Parent decays in acquisition',ylabel='Fraction of required exposure',ylim=(0,3))
ax.xaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{v/1e6:.1f} M'))
ax.legend(fontsize=8)
fig.savefig('figure.svg',metadata={'Date':None})
