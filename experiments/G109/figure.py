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
rows=read('currents.csv')
for lab in ['free','A','B','C']:
 data=sorted([r for r in rows if r['material']==lab],key=lambda r:float(r['K']))
 ax.plot([float(r['K']) for r in data],[float(r['velocity_A']) for r in data],'.-',label=lab)
ax.set(xlabel='Pair momentum (radians per hop)',ylabel='Center velocity (hops/T₀)',title='Binding reduces the current at fixed pair momentum')
ax.legend(title='Material')
ax.grid(alpha=.18,axis='y')
ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'figure.svg',metadata={'Date':None})
plt.close(fig)
