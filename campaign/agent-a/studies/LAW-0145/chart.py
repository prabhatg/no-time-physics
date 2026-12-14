import matplotlib.pyplot as plt
import numpy as np
import csv
ink='#17354B';teal='#00685F';orange='#AA4624';grey='#536678'
rows=list(csv.DictReader(open('ranks.csv')))
def take(a,b,c):
    return next(r for r in rows if [int(r[k]) for k in ('rL','rQ','rQc')]==[a,b,c])
data=[take(i,0,0) for i in range(3)]+[take(6,4,4)]
colors=[orange,teal,grey]
plt.rcParams.update({'text.color':ink,'xtick.color':ink,'ytick.color':ink,'axes.labelcolor':ink,
                     'axes.spines.left':False,'axes.spines.right':False,'axes.spines.top':False,
                     'axes.edgecolor':'#CCD6DB','font.size':10})
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,5),gridspec_kw={'width_ratios':[1.1,1]})
fig.subplots_adjust(left=.14,right=.96,top=.71,bottom=.22,wspace=.25)
fig.text(.04,.91,'Three net families can hide twelve extra pairs',size=17,weight='bold')
fig.text(.04,.83,'Unbroken trinification   /   mass ranks ordered by lepton, quark and antiquark sector',size=11)
pos=np.arange(4)
for ax in (a,b):
    ax.set_yticks(pos)
    ax.set_ylim(3.5,-.65)
    ax.axhline(2.5,color='#B5C2CC',ls=':')
    ax.tick_params(axis='y',length=0)
a.set_yticklabels(['(0, 0, 0)    ','(1, 0, 0)    ','(2, 0, 0)    ','Full lift (6, 4, 4)    '])
a.set_title('Remaining vectorlike pairs',loc='left',weight='bold')
a.set_xticks([0,4,8,12,16])
start=np.zeros(4)
for k,col,label in zip(['pL','pQ','pQc'],colors,['L','Q','Qᶜ']):
    y=np.array([int(r[k]) for r in data])
    a.barh(pos,y,left=start,color=col,height=.56)
    for i,t in enumerate(y):
        if t:a.text(start[i]+t/2,i,label+'  '+str(t),ha='center',va='center',color='white',weight='bold')
    start+=y
for i,t in enumerate(start):a.text(t+.34,i,str(int(t)),va='center',weight='bold')
b.set_yticklabels([])
b.set_title('One-loop gauge coefficients',loc='left',weight='bold')
b.set_xlim(-2,33)
b.set_xticks([0,6,12,18,24,30])
b.grid(axis='x',color='#E4E8EA')
for i,r in enumerate(data):
    x,y=int(r['bC']),int(r['bL'])
    assert r['bL']==r['bR']
    b.plot([x,y],[i,i],color=grey,lw=2,zorder=2)
    b.scatter(x,i,s=95,color=ink,zorder=3)
    b.scatter(y,i,s=30,color='#F7BD58',zorder=4)
    b.text(x-1,i,str(x),ha='right',va='center')
    if y!=x:b.text(y+1,i,str(y),va='center')
fig.text(.59,.13,'Dark marker = color       Gold center = left and right',size=9)
fig.text(.04,.045,'The last row is a gauge-allowed comparison. The first three rows use the candidate local bundle calculation.',size=9)
fig.savefig('spectrum.png',dpi=150)
