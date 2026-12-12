from audit import read, np
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'LAW-0107','axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','font.size':10})
blue,amber,green,slate='#134F78','#B13D16','#007B68','#486184'
fig,axes=plt.subplots(2,2,figsize=(11.4,7.5),layout='constrained')
a,b,c,d=axes.flat
st=read('static')
for ids,name,col in [([0,1,2,3,4],'Standard',blue),([7,8,9],'Softer inner',amber),([14,15,16,17,18],'Stiffer inner',green)]:
    r=st[np.isin(st['id'],ids)]
    a.plot(r['q'],r['center_over_D']-.7487363091276265,'o-',color=col,lw=2,label=name)
a.axhline(0,color=slate,lw=1,ls='--')
a.set(title='A    Recoil can reverse the clock shift',xlabel='Transferred mass q',ylabel='Change of central / outer clock rate')
a.legend(frameon=False,fontsize=9)
u=read('dual')
p=u[(u['perturb']==0)&(u['co']==.8)]
b.bar(['0','.010','.020','.034'],p['mismatch'],color=[green,amber,green,amber],width=.62)
b.axhline(0,color=slate,lw=1)
for j,h in enumerate(p['mismatch']):
    b.text(j,h+.02 if h>-.01 else h-.02,'< 2e−9' if abs(h)<1e-7 else '%+.3f'%h,ha='center',va='bottom' if h>-.01 else 'top')
b.set(title='B    Two fitted returns, two misses',xlabel='Central excitation energy',ylabel='Return mismatch in annulus time',ylim=(-.18,.57))
t=read('repeat');t=t[(t['e']==.02)&(t['q']==.1)]
x=np.arange(4)
c.bar(x-.18,t['fresh_negativity'],width=.36,color=blue,label='Fresh records')
c.bar(x+.18,t['reused_negativity'],width=.36,color=green,label='Reused record')
c.set_xticks(x,['0','.005','.03','.10'])
c.set(title='C    Ideal test clock after 67 cycles',xlabel='Inverse exchange error (radians)',ylabel='Two-qubit negativity',ylim=(0,.56))
c.legend(frameon=False,fontsize=9)
g=read('sky')
for kind,name,color in [('kinetic','Recoil with angular transport',blue),('fluid','Recoil with fluid closure',green),('dust','Zero recoil',amber)]:
    r=g[(g['q']==.3)&(g['alpha']==0)&(g['k']==.2)&(g['kind']==kind)]
    d.plot(r['a'],r['cold']-g[(g['q']==.3)&(g['alpha']==0)&(g['k']==.2)&(g['kind']=='fluid')]['cold'],color=color,lw=2,label=name)
d.set(title='D    Directional stress changes growth',ylabel='Cold tracer minus fluid value',xlabel='Cosmic scale factor')
d.legend(frameon=False,fontsize=9)
for ax in axes.flat:ax.set_axisbelow(True);ax.grid(axis='y',alpha=.2)
p=Path('summary.svg')
fig.savefig(p,metadata={'Date':None})
p.write_text(''.join(line.rstrip()+'\n' for line in p.read_text().splitlines()))
