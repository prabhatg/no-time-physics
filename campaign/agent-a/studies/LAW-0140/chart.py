"""Plot two analytical predictions. No simulated event counts."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,
 'font.family':'DejaVu Sans','text.color':'#1d3246','axes.labelcolor':'#1d3246','axes.spines.left':False})
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,5.5))
fig.subplots_adjust(top=.735,bottom=.235,left=.065,right=.96,wspace=.27)
fig.text(.04,.91,'Two tests of prediction from stored records',fontsize=19,weight='bold')
fig.text(.04,.842,'D4 with one background brane    /    analytical curves    /    no detector data',fontsize=12)
blue,red,teal='#2753a5','#aa4126','#007568'
t=np.linspace(0,.5,501)
g=6-8/(1+2*t)**2
gap=g+1944*t*(4*t*t-12*t+3)/(2*t+3)**6+972*(2*t-3)*(6*t-1)/(2*t+3)**6
a.set_title('DD minus relative scalar response',loc='left',weight='bold',pad=12)
a.plot(t,g,color=blue,lw=2.6,label='Weak one-loop theory')
a.plot(t,gap,color=red,lw=2.6,label='Smooth rival',ls='--')
root=(2/np.sqrt(3)-1)/2
a.scatter([root],[0],s=40,color=blue,zorder=3)
a.annotate('Sign change at 0.07735',(root,0),(.172,-.82),arrowprops={'arrowstyle':'->','color':blue},color=blue)
a.set_ylim(-2.35,5.85);a.set_xlim(0,.5);a.set_yticks([-2,0,2,4])
a.set_xlabel('Squared displacement ratio  t = |Y|² / f²')
a.legend(loc='upper left',frameon=False,fontsize=10,ncol=2,columnspacing=.95,handlelength=2)
h=np.linspace(0,1,1501)
b.set_title('Correct minus wrong per prepared pair',loc='left',weight='bold',pad=12)
b.plot(h,h*h*207/565,color=teal,lw=2.6,label='Independent tags')
b.plot(h,np.maximum(-h/5,772*h/565-1),color=red,lw=2.6,ls='--',label='Worst allowed correlation')
b.set_xlim(0,1);b.set_ylim(-.17,.46)
b.scatter([565/772],[0],s=40,color=red,zorder=3)
b.annotate('73.19% threshold',(565/772,0),(.16,.14),arrowprops={'arrowstyle':'->','color':red},color=red)
b.set_xticks(np.arange(0,1.01,.2));b.xaxis.set_major_formatter(PercentFormatter(1))
b.set_xlabel('Marginal tag acceptance in each sector')
b.legend(loc='upper left',frameon=False,fontsize=10)
for ax in [a,b]:
    ax.set_axisbelow(True);ax.grid(color='#e1e8ee',axis='y')
    ax.axhline(0,color='#7b8996',lw=1,zorder=0)
    ax.spines['bottom'].set_color('#bac2ca');ax.tick_params(length=0,pad=7)
fig.text(.04,.055,'Left   Both theories have the same endpoint photon response.     Right   Both distributions have the same one-sector marginals.',fontsize=10.3)
fig.savefig('comparison.png',dpi=145)
