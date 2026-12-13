from model import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def data(n):
    with open(n+'.csv') as f:return list(csv.DictReader(f))
points=data('curve')
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.8),layout='constrained')
ink='#132f49';blue='#11677f';gold='#b95520'
for a in [ax,bx]:
    a.spines[['right','top']].set_visible(False)
    a.tick_params(length=0,pad=6,colors=ink)
    a.set_axisbelow(True);a.grid(axis='y',color='#e2e7eb')
x=np.array([float(z['score']) for z in points])*100
for field,color,label in [('qnd',blue,'Preserves charge states'),('opt',gold,'Allows feedback')]:
    y=100*np.array([float(z[field]) for z in points])
    ax.plot(x,y,color=color,label=label,lw=2.2)
    ax.scatter(x[80],y[80],color=color,s=40)
    ax.annotate(f'{y[80]:.2f}%',(x[80],y[80]),xytext=(-9,8),textcoords='offset points',ha='right',color=color)
ax.set(xlabel='Forecast agreement with meter (%)',ylabel='Dump charged after reversal (%)',ylim=(-1.5,41))
ax.legend(frameon=False,loc='upper left')
ax.set_title('Minimum disturbance at a given accuracy',weight='bold',color=ink,loc='left',fontsize=12)
r=data('rivals')
labels=['Displaced','Reversed','Both pooled']
F,G=[float(data('scalar')[2][a]) for a in ('F','G')]
p=F/(F+G)
for i,(field,label,color) in enumerate([('AD','Use forecast',blue),('dump','Always guess empty',gold)]):
    a,b=[float(v[field]) for v in r[:2]]
    y=100*np.array([a,b,p*a+(1-p)*b])
    if i:y=100-y
    bars=bx.bar(np.arange(3)+(i-.5)*.37,y,width=.37,color=color,label=label)
    bx.bar_label(bars,fmt='%.2f',color=ink,padding=4)
bx.set(xticks=np.arange(3),xticklabels=labels,ylabel='Correct current charge prediction (%)',ylim=(0,108),yticks=[0,25,50,75,100])
bx.legend(frameon=False,loc='upper left',ncols=2,fontsize=9)
bx.set_title('What does the dump contain now?',weight='bold',color=ink,loc='left',fontsize=12)
fig.suptitle('The recorded event and the present energy state can disagree',color=ink,weight='bold',fontsize=15)
fig.savefig('meter.png',dpi=150)
