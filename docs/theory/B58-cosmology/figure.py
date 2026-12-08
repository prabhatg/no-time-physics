import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'svg.hashsalt':'time-in-physics-b58-lens','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
s=list(csv.DictReader(open('refsdal-input.csv')))
fig,(a,b)=plt.subplots(1,2,figsize=(9,4.4),sharey=True,layout='constrained')
for ax,key,label,obs,span in ((a,'delay','SX minus S1 (observer days)',376,(370.5,381.6)),(b,'ratio','SX / S1 flux ratio',.30,(.27,.35))):
    ax.axvspan(*span,color='#d2e9db')
    ax.axvline(obs,color='#286e59',lw=1)
    for i,r in enumerate(s):
        ax.errorbar(float(r[key]),i,xerr=[[float(r[key+'_minus'])],[float(r[key+'_plus'])]],fmt='o',color='#344d67',capsize=3)
    ax.set_xlabel(label)
a.set_yticks(range(len(s)),[r['model'] for r in s]);a.invert_yaxis()
fig.suptitle('Supernova Refsdal  ·  original model intervals and later light curves')
fig.savefig('refsdal.svg',metadata={'Date':None});plt.close(fig)
