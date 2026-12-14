from pathlib import Path
import csv
import matplotlib as mpl
mpl.use('Agg')
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'LAW-0103','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold'})
import matplotlib.pyplot as plt
import numpy as np
blue,orange,green,dark='#115589','#b94718','#00796c','#535f6f'
fig,ax=plt.subplots(2,2,figsize=(11,7.1),layout='constrained')
a,b,c,d=ax.flat
def read(name):return np.loadtxt(name+'.csv',delimiter=',',skiprows=1).reshape(-1,2,21)
r=read('joint')
for name,label,col in [('joint','Full circuit available',blue),('pin','One flux cell pinned',orange),('cut','Material paths cut',dark)]:
    t=read(name)
    a.plot(t[:,0,0],t[:,0,5]-t[:,1,5],'.-',label=label,color=col)
a.set(title='A    A signal can survive a blocked circuit',xlabel='Time in calibrated ℏ/ε units',ylabel='Clock B difference on phase reversal')
for name,label,col in [('split','1% shift on clock B',orange),('square','Four-body generator',blue)]:
    u=read(name)
    b.plot(r[:,0,0],np.max(abs(u[:,:,6]-r[:,:,6]),1),'.-',color=col,label=label)
b.set(title='B    Same clock A calibration, different waves',xlabel='Time in calibrated ℏ/ε units',ylabel='Max change in far-site probability')
p=np.loadtxt('pulses.csv',delimiter=',',skiprows=1)
for tag,col in zip([-.0001,0,.0001,.0004],[dark,blue,orange,green]):
    rows=p[p[:,0]==tag]
    c.plot(rows[:,1],rows[:,9],'o-',label=f'b = {tag:g}',color=col)
c.set(title='C    Light sent between two moving shells',xlabel='Emission time in middle static chart',ylabel='Received / emitted frequency')
for name,label,col in [('hot','Original hot relic',dark),('decay','Entropy release',blue),('retune','Weaker portal',orange)]:
    vals=np.array([[float(z['k']),float(z['ratio'])] for z in csv.DictReader(open('radiation.csv')) if z['case']==name and z['step']=='0.4'])
    d.plot(*vals.T,'o-',color=col,label=label)
d.set(title='D    Radiation-era density contrast',xlabel='Comoving wavenumber (1/Mpc)',ylabel='Amplitude / cold test species')
for g in ax.flat:
    g.grid(alpha=.15)
    g.legend(fontsize=8,loc='best')
fig.savefig('results.svg',metadata={'Date':None})
f=Path('results.svg')
f.write_text('\n'.join(x.rstrip() for x in f.read_text().splitlines())+'\n')
