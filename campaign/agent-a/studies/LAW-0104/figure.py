from pathlib import Path
import csv,numpy as np
import matplotlib as mpl
mpl.use('Agg')
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'LAW-0104','font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.titleweight':'bold'})
import matplotlib.pyplot as plt
blue,red,green,gray='#15558b','#b84419','#008274','#495868'
fig,axs=plt.subplots(2,2,figsize=(11.4,7.4),layout='constrained')
a,b,c,d=axs.flat
def rows(name):return list(csv.DictReader(open(name+'.csv')))
w=np.loadtxt('wave5_0.csv',delimiter=',',skiprows=1).reshape(-1,2,15)
b.plot(w[:,0,0],w[:,0,9],color=gray,label='Reference return probability')
b.plot(w[:,0,0],w[:,0,10],color=blue,label='Clock A given return')
for t in [5,10]:b.axvline(t,color=red,lw=1,ls=':')
b.set(xlabel='Time in ℏ/ε units',ylabel='Reading',title='B    The same trigger selects two visits')
u=np.loadtxt('gaps.csv',delimiter=',',skiprows=1)
for flag,label,col in [(0,'Reweight energy terms',blue),(1,'All local words',red)]:
    v=u[u[:,1]==flag]
    a.loglog(v[:,0],v[:,3],'o-',color=col,label=label)
vals=[line.split() for line in open('gradient.log') if line.startswith('length')]
a.loglog([float(q[-3]) for q in vals],[float(q[-2]) for q in vals],'o-',color=green,label='10% end-to-end gradient¹')
a.set(xlabel='Number of squares',ylabel='Commutator scale in cell units',title='A    Exact uniqueness, weaker sensitivity')
a.set_xticks([2,4,8,16,32,64,128],labels=['2','4','8','16','32','64','128'])
e=np.loadtxt('emission.csv',delimiter=',',skiprows=1)
for rate,col in [(0,gray),(.25,blue),(.5,red)]:
    z=e[e[:,0]==rate]
    c.plot(z[:,1],z[0,5]-z[:,5],color=col,label=f'Damping {rate:g}')
c.set(xlabel='Shell proper time',ylabel='Energy radiated to infinity',title='C    Recoil and redshift reduce the yield')
n=rows('nuclei')
for tag,col,label in [('early',red,'Initial baryon yield fixed'),('late',blue,'Final baryon yield fixed')]:
    y=[1e5*float(q['D_H']) for q in n if q['n']=='96' and tag in q['case']]
    d.plot(range(4),y,'o-',label=label,color=col)
d.set_xticks(range(4),labels=['0%','50%','99%','100%'])
d.set(xlabel='Fraction converted to visible heat',ylabel='Deuterium / hydrogen × 10⁵',title='D    The baryon calibration matters')
for ax in axs.flat:
    ax.grid(alpha=.15)
    ax.legend(fontsize=8)
fig.supxlabel('¹ The gradient uses the full energy norm. The singular values use unit perturbations orthogonal to energy.',fontsize=9,color=gray)
fig.savefig('results.svg',metadata={'Date':None})
p=Path('results.svg')
p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n')
