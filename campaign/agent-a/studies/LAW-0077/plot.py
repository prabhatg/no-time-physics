import sys,json
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
root=Path(sys.argv[1])
p=json.loads((root/'scores.json').read_text())
l=json.loads((root/'local-scores.json').read_text())
mpl.rcParams.update({'svg.hashsalt':'LAW-0077','svg.fonttype':'none','font.size':10,
    'text.color':'#153148','axes.labelcolor':'#153148','xtick.color':'#153148','ytick.color':'#153148'})
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,3.7),layout='constrained')
for ax in (a,b):
    ax.spines[['top','right','left']].set_visible(False)
    ax.grid(axis='x',color='#dae5ec')
    ax.set_axisbelow(True)
    ax.tick_params(axis='y',length=0)
for j,den in enumerate([64,128]):
    f=[1e9*r['fraction'] for r in p['cases'] if r['den']==den]
    a.plot([min(f),max(f)],[2-j]*2,color='#ad4e29',lw=2)
    a.scatter(f,[2-j]*len(f),s=26,color='#ad4e29',alpha=.75)
a.scatter([0],[0],s=48,color='#00786c')
a.set(yticks=[2,1,0],yticklabels=['Original 1/64','Original 1/128','Repaired 1/64'],
      ylim=(-.5,2.5),xlim=(-.5,11),xlabel='Forbidden fraction (parts per billion)')
a.set_title('Vacuum spectrum',loc='left',fontweight='bold')
a.text(.4,0,'Zero by factorization',va='center',color='#00786c')
v=[100*max(e[k] for r in l for e in r['err'])/lim for k,lim in p['limits'].items()]
b.barh(range(4),v,color='#00786c',height=.53)
b.set(yticks=range(4),yticklabels=['Field + matter','Signed charge','Fluctuations','Commutator'],
      xlabel='Worst error as % of frozen tolerance',xlim=(0,105))
b.invert_yaxis()
b.axvline(100,color='#ad4e29',lw=1.4,ls='--')
for i,n in enumerate(v): b.text(n+2,i,f'{n:.1f}%',va='center')
b.set_title('Repaired readout · 9 new lattices',loc='left',fontweight='bold')
fig.savefig(sys.argv[2],metadata={'Date':None})
svg=Path(sys.argv[2])
svg.write_text('\n'.join(s.rstrip() for s in svg.read_text().splitlines())+'\n')
