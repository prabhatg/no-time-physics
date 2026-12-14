"""Eigenvalue and flux diagrams calculated from exact matrices."""
import matplotlib.pyplot as plt
import numpy as np
from gravity import red as matrix,s
import csv
ink='#162F45';teal='#086B70';red='#BC4B23';pale='#DFE9EE'
plt.rcParams.update({'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,
                     'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
                     'font.size':10,'axes.edgecolor':'#AEC3CC','font.family':'DejaVu Sans'})
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.9),gridspec_kw={'width_ratios':[1.4,1]})
fig.subplots_adjust(top=.73,left=.07,right=.97,bottom=.22,wspace=.28)
fig.text(.045,.91,'One gravity multiplet gives two propagation branches',fontsize=17,weight='bold')
fig.text(.045,.84,'Five graviton and three graviphoton polarizations   /   nonzero curvature correction   /   fixed tidal axes',fontsize=11)
for ax in (a,b):
    ax.set_axisbelow(True);ax.grid(axis='y',color=pale,lw=.8);ax.tick_params(length=0,pad=6)
T=s.diag(1,2,-3);M=matrix(T);q=s.sqrt(2*s.trace(T*T)/3)
z=s.diag(M[:3,:3],M[3:,3:]);u=M.row_join(s.zeros(8,1)).col_join(s.zeros(1,9))
with open('branches.csv','w') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['model','normalized_shift','mode_count'])
    for j,(name,m) in enumerate([('No mixing',z),('Full multiplet',M),('Add neutral scalar',u)]):
        for val,count in m.eigenvals().items():
            h=float(val/q);w.writerow([name,'%.12g'%h,count])
            color=ink if not j else teal if h else red
            a.scatter(j+.11*(np.arange(count)-(count-1)/2),[h]*count,s=44,color=color)
a.set(xticks=[0,1,2],xticklabels=['Omit mixing','Full multiplet','Add free scalar'],ylabel='Normalized shift',xlim=(-.45,2.45),ylim=(-1.27,1.27),yticks=[-1,-.5,0,.5,1])
a.text(2,.13,'third branch',ha='center',color=red,fontsize=9)
T=s.diag(1,-1,0);V=matrix(T)*s.sqrt(3)/2
y=list(map(float,(V[:3,3:]*V[3:,:3]).diagonal()))
b.bar([1,2,3],y,color=[teal,teal,red],width=.56)
b.axhline(.5,color=ink,ls='--',lw=1)
b.text(.62,.54,'mean  ½',fontsize=10)
b.set(xticks=[1,2,3],xticklabels=['Axis 1','Axis 2','Axis 3'],ylabel='Conversion weight',ylim=(0,1.15))
for i,t in enumerate(y):b.text(i+1,t+.03,str(t),ha='center',weight='bold')
fig.text(.056,.06,'Tidal eigenvalues proportional to (1, 2, −3). One dot per mode.',fontsize=9)
fig.text(.612,.06,'Tides (1, −1, 0). Multiply weights by sin² of the pulse angle.',fontsize=9)
fig.savefig('branches.png',dpi=155)
