from audit import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ink='#18324b';teal='#00776d';red='#b24421';gray='#60728a';gold='#ac6910'
plt.rcParams.update({'font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':'#a1afbf','text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})
fig,ar=plt.subplots(2,2,figsize=(12,8),facecolor='#f6f9fc')
fig.subplots_adjust(top=.82,bottom=.116,left=.095,right=.962,wspace=.32,hspace=.58)
fig.text(.057,.933,'Can a clock report its energy without losing its reading?',fontsize=20,weight='bold')
fig.text(.057,.888,'LAW-0113     /     Finite detectors, a gravitational phase and the cost of transferring it',fontsize=12,color=gray)
a,b,c,d=ar.flat
for ax,title in zip(ar.flat,['A    Same mean energy, different contrast','B    How many levels give 90% focus?','C    A two-flight limit, at any width','D    Does the record survive the trip?']):
    ax.set_title(title,loc='left',pad=12,weight='bold',fontsize=13)
for L,kind,label,col in [(128,'launch','128 steps',teal),(64,'launch','64 steps',red),(128,'sharp','Sharp energy',gray)]:
    tab=get('ramsey',L=L,kind=kind)
    a.plot([float(z['t']) for z in tab],[1e3*(1-float(z['visibility'])) for z in tab],'-o',label=label,color=col,ms=4,lw=2)
a.legend(frameon=False,loc='upper left',fontsize=9)
a.set(xlabel='Elapsed exterior time',ylabel='Contrast loss per 1,000')
tab=get('capacity')
for j,(name,col) in enumerate([('upper',red),('lower',teal)]):
    z=one('capacity',W=45+j)
    r=100*float(z[name])
    b.bar(j,r-89.8,bottom=89.8,color=col,width=.48)
    b.text(j,r+.017,('Below 89.957%' if not j else 'Above 90.085%'),ha='center',weight='bold',color=col)
b.set_xticks([0,1],['45 levels\nUpper bound','46 levels\nAttainable lower bound'])
b.set(xlim=(-.65,1.65),ylim=(89.8,90.17),ylabel='Ideal endpoint probability (%)')
b.ticklabel_format(useOffset=False,axis='y')
b.axhline(90,ls='--',color=gray)
for j,(name,v) in enumerate([('10% of signal',58.9423),('100% of signal',86.3443)]):
    c.bar(j,v,color=[gray,teal][j],width=.53)
    c.text(j,v-10,'< %.2f%%'%(np.ceil(v*100)/100),color='white',weight='bold',ha='center')
c.set_xticks([0,1],['10% of signal','100% of signal'])
c.set(ylim=(0,104),ylabel='Focus ceiling (%)',xlabel='Allowed extra loss of contrast')
c.axhline(90,ls='--',color=red);c.text(-.34,93,'90% target',color=red)
for label,col,text in [('copy',red,'Energy copy'),('sine129',teal,'Coherent return')]:
    z=get('latency',label=label)
    d.plot([float(u['time']) for u in z],[100*float(u['both']) for u in z],marker='o',ms=6,lw=0,color=col,label=text)
d.legend(frameon=False,loc='lower left')
d.set(xlabel='Exterior time at a protocol checkpoint',ylabel='Both signs present (%)',ylim=(-3,108),xlim=(4,45))
fig.text(.055,.026,'B and C concern clock focus during transmission. D shows snapshots of the fully delivered pair. A reversible record can disappear and return.',color=gray,fontsize=9.5)
fig.savefig('summary.png',dpi=130)
