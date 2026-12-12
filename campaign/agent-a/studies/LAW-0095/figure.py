import numpy as np,json,matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
mpl.rcParams.update({'svg.hashsalt':'LAW-0095','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b9c8cd','text.color':'#132f46','ytick.color':'#345062','xtick.color':'#345062','axes.labelcolor':'#345062','axes.titleweight':'bold','svg.fonttype':'none'})
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.9),gridspec_kw={'width_ratios':[1.25,1]})
fig.subplots_adjust(left=.075,right=.975,top=.76,bottom=.21,wspace=.28)
fig.text(.035,.91,'A hidden interaction becomes visible when the packets overlap',fontsize=17,weight='bold')
fig.text(.035,.842,'Each point or bar counts all launches, including unsuccessful ones.',fontsize=11)
C=['#00766d','#b04522']
Z=np.load('grid640_68_12.npz')['spec']
x=(np.arange(640)+.5)*4.4/640-2.2
for i,j in enumerate([0,10]):
    y=Z[:,j,::2].sum((1,2,3))*640/4.4
    ax.plot(x,y,lw=2,color=C[i],label=['Original contact','Extra joint phase'][i])
ax.set_xlim(-1,1);ax.set_ylim(bottom=0)
ax.set_xlabel('Energy offset from 16 (model units)')
ax.set_title('Backward detections per unit energy',loc='left',pad=12)
ax.legend(frameon=False,fontsize=9,loc='upper left')
g=json.load(open('grid640_68_12.json'))
for i,keys in enumerate([['early','replay','late'],['defearly','defect','deflate']]):
    p=[np.array(g[k][1])[:,3:].sum() for k in keys]
    bars=bx.bar(np.arange(3)+(2*i-1)*.19,p,width=.35,color=C[i])
    bx.bar_label(bars,fmt='%.3f',fontsize=9,padding=3)
bx.set_title('Release probability',loc='left',pad=12)
bx.set_ylim(0,.81)
bx.set_xticks(range(3),['S earlier','Overlap','R earlier'])
bx.set_xlabel('Launch configuration')
for a in (ax,bx):
    a.set_axisbelow(True);a.grid(axis='y',color='#dbe6eb',linewidth=.7);a.tick_params(length=0,pad=6)
fig.text(.035,.05,'LAW-0095     /     Stationary model     /     640 energy samples     /     Backward means the first detector fired on the incident side.',fontsize=9,color='#476074')
fig.savefig('flux.svg',metadata={'Date':None})
from pathlib import Path
p=Path('flux.svg')
p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
