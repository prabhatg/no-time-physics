"""Characteristic polygons from exact ray coordinates, envelope from stored knots."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from guide import *
from collections import defaultdict
import numpy as np
import csv
ink='#152e46';teal='#01756a';red='#ae4b1d';grey='#d9e1eb';blue='#405bb1'
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,5.1),layout='constrained')
for ax in [a,b]:
    ax.grid(c=grey,alpha=.6);ax.set_axisbelow(True)
    ax.spines[['top','right']].set_visible(False)
    ax.tick_params(length=0,pad=6,colors=ink)
F,G=geometry(1,1,2)
def point(s,r):
    u=s+phase(r,G);v=r+phase(s,F)
    return (float((u-v)/2),float((u+v)/2))
for left,index,color in [(False,0,blue),(True,0,teal),(True,1,red)]:
    p,width=(F if left else G)[index]
    pts=[]
    for n,t in enumerate((p,p+width)):
        ends=(32,0) if left else (0,32)
        l=[(x,float(time_at(x,t,F,G,left))) for x in ends]
        bends=[(point(t,j) if left else point(j,t)) for i,w in (G if left else F) for j in [i,i+w]]
        path=l[:1]+bends+l[1:]
        pts+=path[::-1] if n else path
    a.fill(*zip(*pts),facecolor=color+'32',edgecolor=color,lw=1.4)
for x,y,label,col in [(1,2,'G',blue),(30,3.5,'F₁',teal),(29,10,'F₂',red)]:
    a.text(x,y,label,color=col,size=12,fontweight='bold')
a.set(xlim=(0,32),ylim=(0,50),xticks=range(0,33,4),xlabel='Position along guide',ylabel='Evolution coordinate')
a.set_title('A.   Three pulses in the high setting',loc='left',color=ink,fontweight='bold',pad=15)
a.axvline(18,lw=1,c=ink,ls='--')
a.text(18.55,46,'Probe',color=ink)
ts=defaultdict(list)
for row in csv.DictReader(open('stations.csv')):
    ts[(int(row['high']),row['gap'],row['dF_bit'])].append((float(R(row['x'])),float(R(row['trace']))))
X=np.linspace(14,22,801)
for H,color,label in [(1,red,'High'),(0,teal,'Low')]:
    vals=np.asarray([np.interp(X,*zip(*v)) for (h,g,d),v in ts.items() if h==H])
    b.fill_between(X,vals.min(0),vals.max(0),color=color,alpha=.18)
    for val in vals:b.plot(X,val,lw=1.1,c=color,alpha=.75)
    b.plot([],[],lw=3,c=color,label=label)
b.axhline(2/3,c=ink,lw=1,ls=':')
b.text(21.95,.71,'Decision level',ha='right',color=ink)
for x in (16,18):
    b.axvline(x,color=ink,ls='--',lw=1)
b.text(16,1.52,'Ambiguous',ha='center',backgroundcolor='white',color=ink)
b.text(18,1.52,'Separated',ha='center',backgroundcolor='white',color=ink)
b.set(ylim=(0,1.69),xlim=(14,22),xlabel='Probe position',ylabel='Integrated energy density minus pressure')
b.legend(loc='upper right',frameon=False)
b.set_title('B.   Where can the probe distinguish the bit?',loc='left',color=ink,fontweight='bold',pad=15)
fig.savefig('comparison.png',dpi=130,bbox_inches='tight',pad_inches=.15,metadata={'Software':'LAW-0131'})
