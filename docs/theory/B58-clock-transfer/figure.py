import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'svg.hashsalt':'time-in-physics-b58-bridge','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
y=list(csv.DictReader(open('observations.csv')))
p=list(csv.DictReader(open('predictions.csv')))
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.1),layout='constrained')
for i,r in enumerate(y):
    a.plot([float(r['real']),float(p[i]['mean_only_real'])],[float(r['imag']),float(p[i]['mean_only_imag'])],color='#a3afbb',lw=1)
a.scatter([float(r['real']) for r in y],[float(r['imag']) for r in y],color='#006a63',label='Stopped-history mixture')
a.scatter([float(r['mean_only_real']) for r in p],[float(r['mean_only_imag']) for r in p],marker='x',color='#aa4f33',label='Phase averaged first')
a.set(xlabel='Real fringe quadrature',ylabel='Imaginary fringe quadrature',title='Six held ensembles')
a.legend(frameon=False,fontsize=8)
s=[*csv.DictReader(open('gate-bounds.csv')),*csv.DictReader(open('refinement.csv'))]
for band,color,label in [('ideal','#006a63','Exact conversion'),('conversion_box','#aa4f33','Short-meter uncertainty')]:
    nn=[2,4,8,16,32,64]
    yy=[max(float(r.get('fringe_radius') or r['fringe_radius_bound']) for r in s if r['band']==band and int(r['gates'])==n) for n in nn]
    b.plot(nn,yy,'o-',color=color,label=label)
b.axhline(.01,ls='--',color='#566370',lw=1)
b.set(xlabel='Number of equal sampling intervals',ylabel='Upper bound on complex-fringe error',title='Worst of six ensembles',xscale='log',yscale='log',ylim=(0.0003,.34),xticks=[2,4,8,16,32,64],xticklabels=['2','4','8','16','32','64'])
b.legend(frameon=False,fontsize=8)
fig.savefig('fringes.svg',metadata={'Date':None});plt.close(fig)
