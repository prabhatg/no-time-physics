import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
def read(name):return np.genfromtxt(name+'.csv',names=True,dtype=None,delimiter=',',encoding='utf8')
mpl.rcParams.update({'font.size':10,'axes.facecolor':'#F6F8FA','axes.edgecolor':'#F6F8FA','text.color':'#14283B','axes.labelcolor':'#30475A','xtick.color':'#30475A','ytick.color':'#30475A','legend.frameon':False})
fig,axs=plt.subplots(2,2,figsize=(11,7.2))
fig.subplots_adjust(left=.09,top=.84,right=.97,bottom=.10,wspace=.26,hspace=.56)
navy,teal,red='#203F64','#00877A','#BD4B35'
fig.text(.09,.94,'Can a clock retain a signal when the receiver forgets?',fontsize=18,fontweight='bold')
fig.text(.09,.898,'Fixed spherical shells   /   inner excitation 0.02   /   outer radius 10   /   dimensionless simulation',fontsize=11)
for ax,t in zip(axs.flat,['A    Energy reference','B    Clock entanglement ceiling','C    Where the excitation reaches at T/2','D    Echo with a 33-level reference']):
    ax.set_title(t,loc='left',fontsize=12,fontweight='bold',pad=10)
    ax.set_axisbelow(True);ax.grid(axis='y',color='#DEE6EB')
ax=axs[0,0]
r=read('receiver')
for nm,c in [('box',navy),('normal',red),('sine',teal)]:
    q=r[(r['shape']==nm)&(r['N']>1)]
    ax.loglog(q['N'],1-q['C'],'o-',color=c,label=nm,ms=4)
ax.legend(ncol=3,loc='lower left',fontsize=9);ax.set(xlabel='Initially occupied levels',ylabel='Overlap deficit  1 − C',ylim=(1e-5,1))
ax=axs[0,1]
x=np.linspace(.93,1,500)
ax.fill_between(x,0,np.sqrt(1-x*x),color='#CCE7E5')
ax.plot(x,np.sqrt(1-x*x),color=teal)
ax.scatter([.99],[.2],color=red,zorder=3)
ax.text(.989,.215,'target',ha='right',color=red)
ax.text(.942,.1,'Allowed by the bound',color=navy)
ax.set(xlim=(.93,1.002),ylim=(0,.41),xlabel='One-step reference overlap  C',ylabel='Negativity')
ax=axs[1,0];q=read('profile')
for x,c in [(1,red),(0,teal)]:
    z=q[(q['L']==1024)&(q['x']==x)]
    ax.semilogy(z['j'],z['Pmid'].clip(1e-31),color=c,label='excited' if x else 'ground')
ax.set(ylim=(1e-12,2),xlim=(855,1030),xlabel='Guide site  (receiver at 1024)',ylabel='Site probability')
ax.legend(loc='lower left')
ax=axs[1,1]
q=read('echo');q=q[(q['L']==1024)&(q['N']==33)&(q['shifted']==1)]
ax.bar(['Free','Ideal flips','With store','Guide + flips'],q['negativity'],color=[navy,teal,red,navy],width=.58)
for j,val in enumerate(q['negativity']):ax.text(j,val+.017,format(abs(val),'.4f'),ha='center')
ax.set(ylabel='Negativity',ylim=(0,.60))
fig.savefig('summary.png',dpi=150)
