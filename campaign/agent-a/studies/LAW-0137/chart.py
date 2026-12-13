import csv
import matplotlib.pyplot as plt
import numpy as np
data=np.loadtxt('threshold.csv',delimiter=',',skiprows=1)
fig,(a,b)=plt.subplots(1,2,figsize=(12,5.35))
navy,teal,red='#152d43','#05716b','#ae451d'
fig.subplots_adjust(left=.07,right=.96,bottom=.23,top=.76,wspace=.32)
fig.text(.06,.90,'Charge balance leaves a measurable difference in the model',fontsize=18,weight='bold',color=navy)
for ax in a,b:
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#d9e3ea')
    ax.tick_params(length=0,pad=6,colors=navy)
    ax.set_axisbelow(True)
a.set_title('A.   Photon excess over scalar response',fontsize=13,color=navy,loc='left',pad=13)
a.set_xscale('log')
a.plot(data[:,0],data[:,7],color=teal,marker='o',lw=2,ms=8)
a.axhline(2,ls='--',color=red)
a.text(.013,2.28,'Image annulus alone',color=red,size=10)
a.set_xticks(data[:,0],['0.01','0.1','1','4','10'])
a.set(ylim=(1.55,6.58),xlim=(.006,16))
a.set_xlabel('Dimensionless mass squared   2πα′m²',labelpad=10)
a.set_ylabel('Excess in units of α²/m⁴',labelpad=9)
for i,(x,y) in enumerate(data[:,[0,7]]):
    a.annotate('%.3f'%y,(x,y),xytext=([0,0,18,6,0][i],[10,10,7,12,-14][i]),
               textcoords='offset points',ha='center',color=teal)
b.set_title('B.   Can local counts separate two models?',fontsize=13,color=navy,loc='left',pad=13)
for label,col,mark,model,shift in [('Different speeds',teal,'o','A',-.055),('Equal speeds',red,'s','B',.055)]:
    with open('records.csv') as f:
        r=[x for x in csv.DictReader(f) if x['challenge']=='clean' and x['reader']=='edge'
           and x['theory']==model and x['bias']=='1']
    xs=np.arange(1,4)
    yy=[(2-float(next(x['armed'] for x in r if int(x['n'])==n)))*1e6 for n in xs]
    b.errorbar(xs+shift,yy,yerr=8,color=col,fmt=mark,ms=7,capsize=5,lw=1.6,label=label)
b.legend(loc='upper left',frameon=False,fontsize=10)
b.set_xticks([1,2,3],['First','Second','Third'])
b.set(ylim=(-16,111),xlim=(.6,3.4))
b.set_ylabel('Trace deficit   (2 − Sₙ) × 10⁶',labelpad=8)
b.set_xlabel('Cavity harmonic',labelpad=10)
fig.text(.06,.045,'LAW-0137     •     A uses the local string calculation. Lines join samples.     •     B uses a separate two-mode example with integer count bounds.',size=9,color=navy)
plt.savefig('comparison.png',dpi=160)
