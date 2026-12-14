import matplotlib.pyplot as plt
import numpy as np
import csv
r=np.linspace(1,4,301);D=r*r+r+1
L=3*r*(r*r-1)**2*(r*r-2*r-2)*(2*r*r+2*r-1)/(4*D**5)
R=-(r-1)*(r+1)**3*(2*r*r+r+2)/(D*(r*r+2*r+2)*(2*r*r+2*r+1))
with open('slopes.csv','w') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['shape','norm_slope','log_ratio_slope'])
    w.writerows([['%.10g'%v for v in row] for row in zip(r,L,R)])
navy='#143454';teal='#086964';red='#B54A29';neutral='#627782'
plt.rcParams.update({'text.color':navy,'xtick.color':navy,'ytick.color':navy,'axes.labelcolor':navy,
                     'axes.spines.left':False,'axes.spines.right':False,'axes.spines.top':False,
                     'axes.edgecolor':'#CCD6DB','font.size':10})
fig,axes=plt.subplots(1,2,figsize=(11,4.8))
fig.subplots_adjust(left=.075,right=.97,bottom=.21,top=.73,wspace=.24)
fig.text(.035,.91,'Where the total coupling misses the change',size=17,weight='bold')
fig.text(.035,.835,'Tian–Yau quotient     /     first derivative with respect to the boundary gauge asymmetry at fixed shape',size=11)
p=1+np.sqrt(3)
for ax,y,title,color in zip(axes,[L,R],['Six-flavor norm   dI / dδ','Labeled channels   d ln R / dδ'],[teal,red]):
    ax.set_title(title,loc='left',weight='bold',size=12)
    ax.set_xlabel('Kähler ratio  r = x / y')
    ax.set_xticks([1,1.5,2,2.5,3,3.5,4])
    ax.grid(axis='y',color='#DFE7EB')
    ax.axhline(0,color=neutral,lw=1)
    ax.axvline(p,color=neutral,ls=':',lw=1.2)
    ax.plot(r,y,lw=2.5,color=color)
    v=np.interp(p,r,y)
    ax.scatter(p,v,s=55,zorder=4,color=color,edgecolor='white')
    ax.annotate('r = 1 + √3',(p,v),xytext=(-74,12) if ax==axes[0] else (8,10),textcoords='offset points',color=color,weight='bold')
fig.text(.035,.035,'Analytic predictions at leading order. The second test requires two independently identified matter directions.',size=9)
fig.savefig('slopes.png',dpi=150)
