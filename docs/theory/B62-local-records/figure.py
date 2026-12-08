import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from math import hypot
plt.rcParams.update({'svg.hashsalt':'receiver-b62','axes.spines.top':False,'axes.spines.right':False,'font.size':10})
allrows=list(csv.DictReader(open('observations.csv')))
allrows=[r for r in allrows if r['material']=='ALL' and r['world']=='both' and r['instrument']=='atom']
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.1),layout='constrained')
for port,col in [('cinder','#206c68'),('opal','#916138')]:
    pts=sorted((r for r in allrows if r['layout']==port),key=lambda r:r['link'])
    x=[float(r['real']) for r in pts]; y=[float(r['imag']) for r in pts]
    a.plot(x,y,'-',color=col,lw=2,label=port.capitalize())
    for s,t,k in zip(x,y,['A','B']):
        a.scatter(s,t,color=col)
        a.annotate(k,(s,t),xytext=(3,3),textcoords='offset points')
a.set(xlabel='Real atom fringe',ylabel='Imaginary atom fringe',title='Same round trips, directional links A and B')
a.margins(.22);a.legend(frameon=False)
r=list(csv.DictReader(open('floors.csv')))
keys=['rotor','spin_transverse','spin_longitudinal','atom']
for j,(layout,col) in enumerate([('cinder','#206c68'),('opal','#916138')]):
    sel=[next(float(z['worst_case_floor']) for z in r if z['material']=='ALL' and z['world']=='both' and z['layout']==layout and z['reading']==k) for k in keys]
    b.bar([i+(j-.5)*.34 for i in range(4)],sel,.33,color=col,label=layout.capitalize())
b.axhline(.01,ls='--',color='#545e62',lw=1)
b.set(xticks=range(4),xticklabels=['Rotor','Spin xy','Spin z','Atom'],ylabel='Minimum worst-case error',title='What the common short record cannot resolve')
b.legend(frameon=False)
fig.savefig('directional-links.svg',metadata={'Date':None});plt.close(fig)
