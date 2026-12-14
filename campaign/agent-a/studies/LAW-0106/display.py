import numpy as np, csv
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'LAW-0106','font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.titleweight':'bold'})
import matplotlib.pyplot as plt
def data(name):
    return np.genfromtxt(name+'.csv',names=True,delimiter=',',encoding=None,dtype=None)
def pulse(table,time=24):
    return table[(table['q']==.45)&(table['T']==time)]
bl,rd,te,gr='#155686','#b84116','#00796b','#56677b'
fig,ax=plt.subplots(2,2,figsize=(11.5,7.6),layout='constrained')
a,b,c,d=ax.flat
r=pulse(data('surfaces'))
for field,name,color in [('C_D','Cavity',bl),('I_D','Between shells',te)]:
    a.plot(r['u'],r[field],lw=2.6,label=name,color=color)
a.axhline(1,color=gr,ls='--',label='Exterior reference')
a.set(xlabel='Outgoing light-ray label u',ylabel='Clock rate relative to exterior',title='A    An interior change at fixed exterior mass',ylim=(.72,1.025))
a.legend(loc='lower right',ncol=2,fontsize=8)
f=pulse(data('flight'),6)
b.plot(f['t'],f['enclosed']-.5,label='Still inside',color=bl,lw=2)
b.plot(f['t'],f['radiating'],label='In transit',color=rd,lw=2)
b.plot(f['t'],f['exterior_shell']-.35,label='Delivered',color=te,lw=2)
b.set(xlabel='Spacelike slice label t = u + r',ylabel='Gravitational mass increment',title='B    The packet carries a finite energy budget')
b.legend(loc='lower center',fontsize=8,ncol=3,bbox_to_anchor=(.5,.75))
from shells import shell,a as R,b as B,M
from limits import capacity
from scipy.integrate import solve_ivp
from shells import primitive
u=np.linspace(0,1,501)
duration=data('limits')[-1]['lower_bound']
rate=lambda x:primitive(x/.2)*primitive((1-x)/.2)/.8
m=solve_ivp(lambda s,m:-duration*rate(s)*capacity(m),(0,1),[.95],method='DOP853',rtol=1e-12,atol=1e-14,t_eval=u,max_step=.01).y[0]
g,p=shell(B,m,M,-duration*rate(u)*capacity(m)/6,0)
q=pulse(data('surfaces'),6)
c.plot(q['u'],abs(q['p_outer']/q['outer']),color=rd,label='Original pulse',lw=2.2)
c.plot(6*u,abs(p/g),color=te,label='Reshaped pulse',lw=2.2)
c.axhline(1,color=gr,ls='--',lw=1.2,label='Stress limit')
c.set(xlabel='Outgoing light-ray label u',ylabel='Absolute surface pressure / density',title='C    Pulse shape determines support stress')
c.legend(frameon=False,fontsize=8)
co=data('coherence')
z=co[co['q']==.45]
labs=['Coherent','Thermal 10%','Thermal 50%','Record kept','Local reference','Additive']
index=[0,4,5,1,3,2];h=z['negativity'][index]
d.barh(labs,h,color=[bl,te,te,gr,gr,gr],height=.6)
for j,v in enumerate(h):d.text(v+.009,j,'%.3f'%v if v>.0001 else '≈ 0',va='center',fontsize=9)
d.invert_yaxis()
d.set(xlabel='Two-qubit negativity',xlim=(0,.59),title='D    Coherence is a separate assumption')
for ar in ax.flat:
    ar.set_axisbelow(True);ar.grid(axis='y',alpha=.17)
path=Path('summary.svg')
fig.savefig(path,metadata={'Date':None})
path.write_text(''.join(s.rstrip()+'\n' for s in path.read_text().splitlines()))
