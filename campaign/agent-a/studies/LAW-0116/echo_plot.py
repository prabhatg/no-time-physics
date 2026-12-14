import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from echoes import echoes, np, pi
from matplotlib.ticker import MultipleLocator
fig,axes=plt.subplots(1,2,figsize=(9.5,5.1))
fig.subplots_adjust(top=.77,bottom=.18,wspace=.21,left=.105,right=.96)
fig.text(.055,.905,'Same clock totals, opposite echo loops',color='#172f46',fontsize=16,weight='bold')
fig.text(.055,.84,'Simulated hub reception over one cycle     /     ω = 0.6     /     load contrast = 0.2     /     A = 0.001',color='#43596d',fontsize=10)
for ax,s,color in zip(axes,(1,-1),('#105f88','#ab4127')):
    p=np.linspace(0,2*pi,1025)
    x,y=[echoes(p,.6,.2,.001,s,k)*1000 for k in (1,-1)]
    ax.axhline(0,color='#ced8e0',lw=1)
    ax.axvline(0,color='#ced8e0',lw=1)
    ax.plot(x,y,color=color,lw=2)
    for j in [164,676]:
        ax.annotate('',xy=(x[j+13],y[j+13]),xytext=(x[j-13],y[j-13]),arrowprops=dict(arrowstyle='-|>',color=color,lw=2,mutation_scale=18))
    ax.set(xlim=(-5.3,5.3),ylim=(-5.3,5.3),aspect='equal',xlabel='Right echo delay change  (× 10⁻³)')
    ax.text(0,.34,'Clockwise' if s>0 else 'Counterclockwise',ha='center',fontsize=11,color=color,weight='bold')
    ax.text(.25,-.66,'Area / A² = '+('−' if s>0 else '+')+'51.0613',ha='center',color=color,fontsize=9)
    ax.set_title(('Positive' if s>0 else 'Negative')+' outward momentum along x',fontsize=10,color=color,pad=7)
    for spine in ax.spines.values():spine.set_visible(False)
    ax.tick_params(length=0,labelcolor='#465565')
axes[0].set_ylabel('Left echo delay change  (× 10⁻³)')
fig.text(.5,.036,'Delays are relative to the resting round trip in model time units. Arrows follow reception order.',ha='center',fontsize=9,color='#43596d')
plt.savefig('echo-loop.png',dpi=135)
