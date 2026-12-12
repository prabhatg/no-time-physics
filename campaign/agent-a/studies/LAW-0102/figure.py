import matplotlib as mpl
mpl.use('Agg')
mpl.rcParams.update({'svg.hashsalt':'LAW-0102','svg.fonttype':'none','font.size':10,
                     'axes.spines.right':False,'axes.spines.top':False,'axes.titleweight':'bold'})
import matplotlib.pyplot as plt
import numpy as np,csv
from pathlib import Path
def data(name,fields,**filters):
    return np.array([[float(row[k]) for k in fields.split()] for row in csv.DictReader(open(name+'.csv')) if all(row[k]==str(v) for k,v in filters.items())]).T
fig,axs=plt.subplots(2,2,figsize=(11,7.2),layout='constrained')
a,b,c,d=axs.flat
blue,red,teal,gray='#11457A','#C4541D','#048372','#626873'
def cav(s):return data('cavity','T XA XB site2 connected',modes=12,state=s)
t=cav('i')[0]
for line,col,label in zip((cav('i')-cav('-i'))[1:],[blue,red,teal,gray],['Clock A','Clock B','Light','Correlation']):
    a.plot(t/np.pi,line*1e4,'.-',color=col,label=label)
a.set(title='A    Same energy spectrum, different phase',xlabel='Dust time / π',ylabel='Reading difference  × 10⁴')
a.legend(ncol=2,fontsize=8)
x,y=np.loadtxt('wide.csv',delimiter=',',skiprows=1).T
b.plot(x+.2,y,color=blue,lw=1.6)
b.axhline(.038,color=red,ls='--',label='Lower bound with interpolation allowance')
b.set(title='B    Fitting one constant in the two-level cell',xlabel='Vacuum offset (cell units)',ylabel='Smallest sampled max error per bin',ylim=(0,None))
b.legend(fontsize=8)
for key,label,col in [('retune','Refit portal',gray),('decay','Decay at 30 MeV',blue),('late','Decay at 15 MeV',red),('early','Decay at 60 MeV',teal)]:
    T,S=data('bath','T_GeV entropy',case=key)
    c.semilogx(T*1000,S,color=col,label=label)
    if key in ['retune','decay']:
        k,f,r=data('response','k_Mpc_inverse free response',case=key)
        d.plot(k,r,color=col,label=label)
        d.plot(k,f,ls=':',color=col)
c.invert_xaxis()
c.set(title='C    Heating the bath after particle production',xlabel='Temperature (MeV), cooling →',ylabel='Comoving entropy / initial')
c.legend(fontsize=8)
d.axhline(.5,ls='--',lw=.8,color=gray)
d.set(title='D    Two ways to fit the same cold density',xlabel='Comoving wavenumber (1/Mpc)',ylabel='Normalized density amplitude',xlim=(0,5500))
d.legend(title='Dotted curves omit self-gravity',fontsize=8,title_fontsize=8)
for ax in axs.flat:ax.grid(True,alpha=.13)
fig.savefig('results.svg',metadata={'Date':None})
p=Path('results.svg')
p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n')
