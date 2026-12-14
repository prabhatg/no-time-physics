import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from law import *
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.9),layout='constrained')
ink='#15314a';teal='#0e756f';red='#ba5427';violet='#7255a1'
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',color='#d8e2eb');ax.set_axisbelow(True);ax.tick_params(length=0,pad=6,colors=ink)
r=np.linspace(0,4,300)
a.fill_between(r,(r-1)**2,1+2*r,color='#a8ded5',alpha=.8)
a.plot(r,(r-1)**2,color=teal);a.plot(r,1+2*r,color=teal)
a.scatter([4,4,1],[9,4,21],s=60,c=[ink,red,red],zorder=4)
a.text(3.88,9.6,'Quadratic  (4, 9)',ha='right',color=ink)
a.text(3.88,4,'Cyclic square  (4, 4)',ha='right',color=red,va='center',bbox=dict(facecolor='white',edgecolor='none',alpha=.9))
a.text(1.15,21,'Nonlinear  (1, 21)',va='center',color=red)
a.annotate('Allowed by positive\nangular transfer',xy=(1.55,2),xytext=(.18,12.8),color=teal,arrowprops=dict(arrowstyle='->',color=teal))
a.set(xlabel='Two-unit energy / J',ylabel='Three-unit energy / J',xlim=(-.15,4.3),ylim=(-.8,23),yticks=[0,4,9,15,21])
a.set_title('One link constrains the next reading',color=ink,weight='bold',loc='left',pad=12)
n=np.arange(-3,4)
for y,c,marker,label in [(6+1.5*(1-n),red,'s','Correlated links'),(6+.5*(2+n)*(1-n),violet,'^','Charge-dependent contact'),(n*0+6,teal,'o','Independent links')]:
    b.plot(n,y,marker=marker,color=c,lw=2,label=label,markersize=6)
b.legend(frameon=False,fontsize=9,loc='upper right')
b.set(xticks=n,xlabel='Initial circulation n',ylabel='Three-transfer work / J',ylim=(0,14))
b.set_title('A charged loop distinguishes rivals',color=ink,weight='bold',loc='left',pad=12)
fig.suptitle('What one unit of field energy can predict',color=ink,fontsize=16,weight='bold')
fig.savefig('comparison.png',dpi=150)
