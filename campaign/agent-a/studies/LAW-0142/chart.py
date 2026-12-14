import numpy as np
import matplotlib.pyplot as plt
import csv
ink='#172F44';teal='#076C6E';red='#B0451B';pale='#DFE9EE'
plt.rcParams.update({'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,
                     'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
                     'font.size':10,'axes.edgecolor':'#AEC3CC','font.family':'DejaVu Sans'})
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.65),gridspec_kw={'width_ratios':[1.65,1]})
fig.subplots_adjust(top=.73,left=.075,right=.97,bottom=.24,wspace=.28)
fig.text(.045,.91,'Where a six-particle scattering channel vanishes',fontsize=17,weight='bold')
fig.text(.045,.835,'Local four-derivative prediction   /   two incoming photons   /   resolved final states',fontsize=11)
for ax in a,b:
    ax.set_axisbelow(True);ax.grid(axis='y',color=pale,lw=.8)
    ax.tick_params(length=0,pad=7)
v=np.arange(1,140)/20
E=(3.75+5+v+np.hypot(7-v,.75))/2
P=-2*(v-1)*(v-6)
with open('scan.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['v','E_beam','P_normalized','D_normalized','intensity_ratio'])
    for x,e,p in zip(v,E,P):w.writerow([x,'%.10g'%e,'%.10g'%p,3,'%.10g'%(p*p/9)])
a.plot(v,P**2/9,lw=2.5,color=teal)
a.axhline(1,color=ink,ls=':',lw=1)
a.scatter([1,6],[0,0],color=red,zorder=3)
for x in (1,6):a.text(x,.9,'zero',color=red,ha='center',weight='bold')
a.set(xlim=(0,7),ylim=(-.6,19),yticks=[0,4,8,12,16],xlabel='Transverse momentum share v  (out of 7)',ylabel='Mixed / reference intensity')
b.axhline(1,color=ink,ls=':',lw=1)
b.bar([0,1],[0,100/81],width=.5,color=[teal,red])
b.plot([-.25,.25],[0,0],lw=3,color=teal)
b.text(0,.06,'0',ha='center',color=teal,weight='bold')
b.text(1,100/81+.06,'100 / 81',ha='center',color=red,weight='bold')
b.set(xlim=(-.55,1.55),ylim=(-.05,1.55),xticks=[0,1],xticklabels=['v = 6','Swap legs 4 and 5'],ylabel='Mixed / reference intensity')
fig.text(.046,.034,'Ratios at matched momenta and unit acceptance. Higher derivatives and finite resolution can fill either zero.',fontsize=10)
fig.savefig('comparison.png',dpi=150)
