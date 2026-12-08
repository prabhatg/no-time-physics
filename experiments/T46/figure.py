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
rows=read('unread_trace.csv');obs=read('observations.csv')
for N in ['9','17']:
 data=[r for r in rows if r['N']==N and float(r['t'])<=40]
 ax.plot([float(r['t']) for r in data],[float(r['occupation']) for r in data],label=f'Unmonitored, {N} states')
data=[r for r in obs if r['case'].startswith('9:1:1.0:')]
ax.plot([float(r['case'].split(':')[-1]) for r in data],[float(r['no_click']) for r in data],'o--',label='No click with unit-spaced inspections')
ax.set(xlabel='Exposure (T₀)',ylabel='Probability',title='Coherent return and monitored survival record different events')
ax.legend()
ax.grid(alpha=.18,axis='y')
ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'figure.svg',metadata={'Date':None})
plt.close(fig)
