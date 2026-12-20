import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','svg.hashsalt':'339','text.color':'#132f45','axes.labelcolor':'#132f45','xtick.color':'#395467','ytick.color':'#395467','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b2c3cd'})
fig,(a,b,c)=plt.subplots(1,3,figsize=(12,4.65))
fig.subplots_adjust(left=.06,right=.975,bottom=.24,top=.72,wspace=.38)
fig.text(.045,.89,'When does matter leave a record in geometry?',fontsize=17,weight='bold')
fig.text(.046,.815,'One real field   /   coherent comparison with the isolated register state   /   all outcomes retained',fontsize=10)
green='#05786f';rust='#c05726';blue='#34589b'
s=[row.split() for row in Path('scaling.log').read_text().splitlines()]
for ax in (a,b,c):
    ax.grid(axis='y',color='#e3eaee');ax.set_axisbelow(True)
for key,color,label in [('critical',blue,'Critical'),('run',green,'Running'),('fixed',rust,'Fixed')]:
    rows=[row for row in s if row[0]==key]
    a.plot([int(r[1]) for r in rows],[float(r[12]) for r in rows],'-o',color=color,label=label,ms=4)
a.set_xscale('log',base=2);a.set_xticks([32,64,128,256,512],['32','64','128','256','512'])
a.set_ylim(-.03,1.05);a.set_xlabel('Events in whole square');a.legend(frameon=False,loc='center left',fontsize=8)
a.set_title('Whole-order visibility',loc='left',weight='bold',fontsize=11)
rs=[row.split() for row in Path('refine.log').read_text().splitlines() if row.startswith('A m')]
A=[.25,1,4]
for j,(key,color,label) in enumerate([('zero',green,'512 events, μ = 0'),('mass',rust,'512 events, running μ')]):
    sub=[row for row in s if row[0]==key and row[2]=='512']
    b.bar(np.arange(3)+.23*(j-1),[float(r[14]) for r in sub],.21,color=color,label=label)
b.bar(np.arange(3)+.23,[float(r[-3]) for r in rs if r[-7]=='26'],.21,color=blue,label='Limit estimate')
b.set_xticks(range(3),['¼','1','4']);b.set_xlabel('Scaled patch area A');b.set_ylim(0,.405);b.legend(frameon=False,fontsize=8,loc='upper left')
b.set_title('Patch dark probability',loc='left',weight='bold',fontsize=11)
for m,key,color,label in [(0,'strict',rust,'Strict midpoint grid'),(1,'corrected',green,'Corrected Legendre')]:
    data=[(int(r[2]),(1-float(r[5]))/2) for r in s if r[:2]==['mesh','4.0']] if not m else [(int(r[-7]),float(r[-3])) for r in rs if r[-8]=='4.0']
    c.plot(*zip(*data),'-o',label=label,color=color,ms=4)
c.set_xticks([6,10,14,18,22,26]);c.set_ylim(.03,.375);c.legend(frameon=False,fontsize=8,loc='lower right');c.set_xlabel('Basis size or grid points per axis')
c.set_title('Numerical check at A = 4',loc='left',weight='bold',fontsize=11)
fig.text(.046,.062,'Fixed ε = ½. Running ε = n⁻³ᐟ⁴. Critical ε = 1/n. Patch results use ε = A/n. The two estimators at right target the same dark probability.',fontsize=9)
fig.savefig('results.svg',metadata={'Date':None})
p=Path('results.svg')
p.write_text(''.join(line.rstrip()+'\n' for line in p.read_text().splitlines()))
