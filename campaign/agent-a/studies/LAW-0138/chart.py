import matplotlib.pyplot as plt
import csv
import numpy as np
navy,teal,red,gold='#132e42','#087668','#a33a1e','#a36806'
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5))
fig.subplots_adjust(left=.07,right=.96,top=.76,bottom=.24,wspace=.38)
fig.text(.058,.905,'What a pulse leaves behind, and what an observer can predict',weight='bold',size=16,color=navy)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=7,colors=navy)
    ax.set_axisbelow(True)
a.set_title('Same focusing, different conversion',loc='left',color=navy,pad=12,size=13)
with open('slabs.csv') as f:
    tab={r['signs']:float(r['conversion']) for r in csv.DictReader(f) if r['g_abs']=='0.8'}
words=['PPMM','PMPM','PMMP']
a.set(xlim=(0,31),ylim=(-.55,2.55))
for i,word in enumerate(words[::-1]):
    p=100*tab[word]
    a.barh(i,p,color=teal,height=.48)
    a.text(p+.65,i,f'{p:.2f}%',color=navy,va='center',size=11)
a.set_yticks([0,1,2],['+ − − +','+ − + −','+ + − −'])
a.set_xticks([0,10,20,30])
a.grid(axis='x',color='#e2e9ee')
a.set_xlabel('Photon to tensor conversion (%)',labelpad=12)
b.set_title('A spatial record can bound the phase',loc='left',pad=12,size=13,color=navy)
b.axvline(.355,ls='--',color=red,lw=1.5)
b.text(.368,2.43,'Decision boundary',size=9.5,color=red)
b.set(xlim=(0,.9),ylim=(-.48,2.76))
b.set_yticks(range(3),['Weak pulse','Lens pair','Strong pulse'])
for i,(lo,hi,y,col) in enumerate([(.087,90/954,.09,teal),(.3,.6,None,gold),(.572,575/695,.64,teal)]):
    b.hlines(i,lo,hi,lw=6,color=col)
    if y:
        b.plot(y,i,'o',color=navy,ms=6)
    else:
        b.plot([.35,217/600],[i,i],marker='o',ls='',color=navy,ms=4)
    b.text((lo+hi)/2,i+.21,['Low','Abstain','High'][i],ha='center',color=col)
b.set_xlabel('Integrated focusing strength K',labelpad=12)
fig.text(.059,.048,'LAW-0138    •    Left: four equal cells and a common joint phase of 1.92 rad.    Right: allowed ranges and actual values (dots).'.replace('Left:','Left shows').replace('Right:','Right shows'),size=9.4,color=navy)
plt.savefig('comparison.png',dpi=145)
