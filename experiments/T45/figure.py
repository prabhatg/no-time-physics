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
rows=read('observations.csv')
for lab in ['B','C']:
 for prep in ['assembled','vertical']:
  data=[r for r in rows if r['case'].startswith(f'{lab}:{prep}:')]
  ax.plot([float(r['case'].split(':')[-1]) for r in data],[float(r['p_y']) for r in data],'.-' if prep=='assembled' else 'x--',label=f'{lab}, {prep}')
ax.set(xlabel='Exposure (T₀)',ylabel='Y-plus probability',title='An internal-state analyzer reads the composite phase')
ax.set_ylim(0,1.03)
ax.legend(ncol=2)
ax.grid(alpha=.18,axis='y')
ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'figure.svg',metadata={'Date':None})
plt.close(fig)
