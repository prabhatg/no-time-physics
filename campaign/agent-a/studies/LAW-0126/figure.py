import matplotlib.pyplot as plt
import numpy as np
import csv
def read(n):
    with open(n+'.csv') as f:return list(csv.DictReader(f))
rows=read('ledger');cases=read('occupation')
fig,axes=plt.subplots(1,2,figsize=(10.6,4.6),layout='constrained')
ink='#132f49';blue='#126782';gold='#d07e28'
for ax in axes:
    ax.spines[['top','right','left']].set_visible(False)
    ax.tick_params(length=0,pad=7,colors=ink)
    ax.set_axisbelow(True);ax.grid(axis='y',color='#dde5eb')
ax=axes[0];x=np.arange(3)
for offset,noise,c,label in [(-.18,0,blue,'Ideal'),(.18,1,gold,'Correctly read with losses')]:
    y=[100*float(rows[i+noise]['correctRead']) for i in (0,4,2)]
    bars=ax.bar(x+offset,y,.34,color=c,label=label)
    ax.bar_label(bars,fmt='%.2f',padding=4,color=ink)
ax.set(xticks=x,xticklabels=['Forecast','Blind','Reversed'],ylim=(0,24),ylabel='Joint outcome per preparation (%)')
ax.set_title('Effect of the decision rule',loc='left',weight='bold',color=ink,pad=13)
ax.legend(loc='upper right',frameon=False,fontsize=9)
ax=axes[1]
data=sorted((float(r['g']),100*float(r['blankLatch'])) for r in cases
        if r['r']=='4' and r['d']=='3' and r['kind']=='real' and float(r['shift'])==0)
x=np.arange(len(data));y=[b for a,b in data]
ax.scatter(x,y,color=[gold if a==.5 else blue for a,b in data],s=60)
ax.vlines(x,0,y,colors=blue,alpha=.4)
ax.set(xticks=x,xticklabels=['0','1/32','1/4','1/2','1','2','8'],ylim=(-2,46),
       ylabel='Joint outcome given admission (%)',xlabel='Brake coupling g  (selected values)')
ax.set_title('Effect of the receiver',loc='left',weight='bold',color=ink,pad=13)
for i,h in enumerate(y):
    ax.text(i,h+2,'< 10⁻¹²' if i==6 else f'{h:.2f}',ha='center',color=ink)
fig.suptitle('Displaced load and cleared predictor  ·  four channels, three flight links',weight='bold',color=ink)
fig.savefig('transfer.png',dpi=155)
