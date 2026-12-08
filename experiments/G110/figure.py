from pathlib import Path
import csv,sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
matplotlib.rcParams.update({'svg.hashsalt':'bound-source-clocks', 'font.family':'DejaVu Sans','figure.figsize':(7.2,4.25),'font.size':10})
out=Path(sys.argv[1])
def read(name):
    with (out/name).open() as f:return list(csv.DictReader(f))
fig,ax=plt.subplots(layout='constrained')
rows=read('observations.csv');data=[r for r in rows if r['case'].endswith(':1:4')]
x=list(range(len(data)))
for i,(k,label) in enumerate([('no_click','No source click'),('p_x','Bound-clock X+')]):
 ax.bar([j+(i-.5)*.33 for j in x],[float(r[k]) for r in data],.33,label=label)
ax.set_xticks(x,[r['case'].split(':')[0] for r in data]);ax.set(ylabel='Probability',xlabel='Support condition',title='Two material clocks read at the fourth one-tile echo')
ax.set_ylim(0,1);ax.legend()
ax.grid(alpha=.18,axis='y')
ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'figure.svg',metadata={'Date':None})
plt.close(fig)
