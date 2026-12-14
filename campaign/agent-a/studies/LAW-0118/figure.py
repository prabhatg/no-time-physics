from audit import rows,unpack
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
blue='#135489';teal='#067569';red='#b24524';ink='#182e48';grey='#536577'
plt.rcParams.update({'font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':'#b2c2d0',
'axes.labelcolor':ink,'text.color':ink,'xtick.color':grey,'ytick.color':grey,'legend.frameon':False})
fig,(a,b,c)=plt.subplots(1,3,figsize=(14.5,5.4),gridspec_kw={'width_ratios':[1.25,1,1]})
fig.subplots_adjust(left=.118,right=.97,top=.74,bottom=.265,wspace=.36)
fig.text(.034,.9,'What can an observer predict without a clock reading?',weight='bold',fontsize=21)
fig.text(.035,.832,'LAW-0118    /    Relativistic scattering model     /     All data are simulations in model units',fontsize=11,color=grey)
for ax,t in zip((a,b,c),['A    When the observer committed','B    Changing the release rule','C    A missing photon changes the clock']):
    ax.set_axisbelow(True);ax.grid(axis='y',color='#d2dce3',lw=.6)
    ax.set_title(t,loc='left',weight='bold',pad=14,fontsize=11)
for i,(src,pol,label) in enumerate([('trials','adaptive','Original adaptive'),('trials','alternating','Original fixed'),
    ('refined','full','Tighter fixed'),('refined','early','Early stop'),('refined','adaptive','Tighter adaptive'),('refined','robust','Bias allowed')]):
    r=[v for v in rows(src) if v['policy']==pol]
    n=sum(int(v['sign'])!=0 for v in r)
    a.barh(5-i,n,color=blue if i<2 else teal if i<5 else red,height=.55)
    a.text(n+2,5-i,str(n),va='center',weight='bold')
    a.text(-.03,5-i,label,ha='right',va='center',transform=a.get_yaxis_transform(),fontsize=9)
a.set(yticks=[],xlim=(0,101),xlabel='Signed decisions out of 128')
rr=[r for r in rows('refined') if r['policy']=='adaptive' and int(r['sign'])]
rr.sort(key=lambda v:float(v['P']))
for i,r in enumerate(rr):
    x=float(r['P']);l=float(r['Pmin']);h=float(r['Pmax'])
    color=red if l<0<h else blue
    b.vlines(i,l,h,color=color,lw=1.2);b.scatter(i,x,s=5,color=color)
b.axhline(0,lw=.8,c=grey)
b.set(xlabel='Cases ordered by nominal impulse',ylabel='Outward impulse difference')
b.text(.03,.89,'16 actual sign reversals',transform=b.transAxes,color=red,fontsize=9.5)
v=unpack('two')
normal,loss=v[::2],v[1::2]
ix=np.argsort([r['r'] for r in normal])
for vals,color,label in [(normal,blue,'Elastic latch'),(loss,red,'Hidden emission')]:
    y=np.array([1000*(r['r']-r['rPred']) for r in vals])
    c.plot(y[ix],lw=1.6,c=color,label=label)
c.fill_between(range(128),*[(np.array([1000*(r[k]-r['rPred']) for r in normal]))[ix] for k in ('rLo','rHi')],color=blue,alpha=.15)
c.set(xlim=(0,127),ylim=(-8,4),xlabel='Cases ordered by flight ratio',ylabel='Flight-ratio residual (× 10⁻³)')
c.legend(loc='lower left',bbox_to_anchor=(0,1.0),ncol=2,fontsize=8,handlelength=1.4,borderaxespad=0)
fig.text(.035,.106,'A    Remaining cases are unresolved.       B    Vertical lines vary the daughter recoil at fixed records.       C    Shading shows bounds from energy bins.',color=grey)
fig.text(.035,.05,'The clocks and the gravitational response test the same scattering rule. Neither supplies the observer with a deadline.',color=ink)
fig.savefig('summary.png',dpi=130)
