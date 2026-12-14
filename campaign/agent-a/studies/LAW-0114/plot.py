from common import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
ink='#172d44';teal='#02766c';red='#ba492e';gray='#60748c'
plt.rcParams.update({'font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':'#a1afbf','text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})
fig,ax=plt.subplots(2,2,figsize=(12,8.4),facecolor='#f6f9fc')
fig.subplots_adjust(top=.82,bottom=.129,left=.091,right=.968,wspace=.26,hspace=.41)
fig.text(.06,.934,'When the same source sets gravity and radiation',fontsize=20,weight='bold')
fig.text(.06,.887,'LAW-0114     /     Weak-field predictions above and a separate engineered clock channel below',fontsize=12,color=gray)
for a,title in zip(ax.flat,['A    A spherical pulse tests the scalar mode','B    Equal static pull, different wave power','C    Reversing a hop undoes the gate','D    Longer memory costs clock contrast']):
    a.set_title(title,loc='left',pad=13,fontsize=12,weight='bold')
a,b,c,d=ax.flat
for q,color in [(.25,red),(0,teal)]:
    tab=[r for r in data('strain') if r['source']=='sphere' and float(r['q'])==q]
    a.plot([float(r['retarded']) for r in tab],[1e6*float(r['xArm']) for r in tab],color=color,lw=2,label='25% scalar' if q else 'Tensor only')
a.set(xlabel='Time after the wavefront',ylabel='Arm strain × 10⁶',xlim=(-4,36))
a.legend(frameon=False,loc='lower right',fontsize=9)
q=np.linspace(0,1)
for y,col,lab in [(1+q*0,ink,'Static force'),(1-q,teal,'Light delay'),(1-5*q/6,red,'Circular orbit power')]:b.plot(q*100,y,color=col,label=lab,lw=2.2)
b.set(xlabel='Scalar share of the static force (%)',ylabel='Ratio to tensor prediction',ylim=(-.04,1.07))
b.legend(frameon=False,loc='lower left',fontsize=9)
tab=[r for r in data('link') if r['rule']=='chain' and r['width']=='129' and r['x']=='0.02']
for key,col,label in [('complete',ink,'Past final gate'),('focusB',teal,'Clock focus'),('copiedFocus',red,'Focus with leak')]:
    c.plot([float(r['fraction']) for r in tab],[100*float(r[key]) for r in tab],color=col,lw=2,label=label)
c.set(xlabel='Elapsed time in nominal flights',ylabel='Probability (%)',ylim=(-4,107),xlim=(0,7))
c.legend(frameon=False,fontsize=9,loc='center left')
x=np.array([0,1,2])
for i,(L,col) in enumerate([(128,gray),(1024,teal)]):
    rows=[r for r in data('combined') if r['W']=='129' and r['route']=='base' and int(r['L'])==L and float(r['flights'])>=5]
    y=[100*min(float(r['lower']) for r in rows),100*float(rows[0]['focus']),100*(1-float(rows[0]['targetHere']))/(1-float(rows[0]['target128']))]
    br=d.bar(x+(i-.5)*.36,y,width=.33,color=col,label=str(L)+' steps')
    d.bar_label(br,fmt='%.1f',padding=2,fontsize=9)
d.set_xticks(x,['Joint lower\nbound','Focus during\nshift','Original signal\nretained'])
d.set(ylabel='Percent',ylim=(0,134))
d.legend(ncol=2,frameon=False,loc='upper center',fontsize=9)
fig.text(.06,.035,'D uses a 129-level packet and the lowest joint bound sampled from five to six flights. Signal means visibility loss.',color=gray)
fig.savefig('summary.png',dpi=125)
