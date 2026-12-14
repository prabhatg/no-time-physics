import matplotlib.pyplot as plt
import numpy as np

import csv
r,y,*_=np.loadtxt('threshold.csv',skiprows=1,unpack=True,delimiter=',')
with open('records.csv') as f:
    readings={row['setting']:-float(row['armed_cycles']) for row in csv.DictReader(f)}
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.65))
fig.subplots_adjust(left=.08,bottom=.2,top=.77,right=.95,wspace=.46)
navy,blue,red='#132C40','#006B70','#A63622'
for ax in [a,b]:
    for side in ax.spines.values():side.set_visible(False)
    ax.tick_params(length=0,pad=6,colors=navy)
    ax.set_axisbelow(True)
fig.text(.055,.90,'What changes when the branes move apart?',size=18,weight='bold',color=navy)
a.set_title('Photon excess / light-matter estimate',loc='left',color=navy,pad=13,size=12)
a.set_xscale('log')
a.set_xticks(r,['0.01','0.1','1','4'])
a.grid(axis='y',color='#dfe5e9')
a.axhline(1,color=red,linestyle='--',lw=1)
a.plot(r,y,'o-',color=blue,lw=1.6,ms=8)
a.set(xlim=(.006,8),ylim=(-.03,1.11))
a.set_xlabel('Dimensionless mass squared   2πα′m²',labelpad=9)
for x,v,dx,dy in zip(r,y,[0,-11,12,3],[-18,-21,12,16]):
    a.annotate(f'{v:.3f}',(x,v),xytext=(dx,dy),textcoords='offset points',ha='center',color=blue)
b.set_title('Photon lag after 2²⁰ scalar cycles',loc='left',color=navy,pad=13,size=12)
labels=['mass','base','twice']
xx=[readings[j] for j in labels]
b.set_yticks(range(3),['Twice mass','Reference','Twice bias'])
b.set(xlim=(-.065,3.55),ylim=(-.6,2.65))
b.set_xticks(range(4))
b.grid(axis='x',color='#e0e5e9')
b.axvline(0,color=red,linestyle='--',lw=1)
b.barh(range(3),xx,color=blue,height=.38,xerr=.02,error_kw=dict(ecolor=navy,capsize=4))
for i,f in enumerate(xx):b.text(f+.09,i,'%.3f'%f,va='center',color=navy)
b.set_xlabel('Cycles in the leading light-matter model',labelpad=9)
fig.text(.055,.032,'LAW-0136    •    Isolated one-loop calculation at four masses (left)    •    Ideal clock forecasts with ±0.02 cycle budget (right)',size=9,color=navy)
plt.savefig('comparison.png',dpi=150)
