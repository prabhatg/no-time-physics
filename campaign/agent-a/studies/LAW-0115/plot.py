from source import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
ink='#192e47';teal='#007568';red='#b74325';gray='#556f8d'
plt.rcParams.update({'font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':'#9aacbb','text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})
fig,ax=plt.subplots(2,2,figsize=(12,8.8),facecolor='#f6f9fc')
fig.subplots_adjust(top=.822,bottom=.134,left=.10,right=.966,wspace=.27,hspace=.44)
fig.text(.058,.933,'How a finite source can imitate a scalar wave',fontsize=21,weight='bold')
fig.text(.06,.887,'LAW-0115     /     Elastic source, delayed reaction and a conditional quantum transfer test',fontsize=12,color=gray)
for a,title in zip(ax.flat,['A    Equal work, different tensor leakage','B    A small defect can erase the gain','C    Where the oscillator energy goes','D    How much of the field must return?']):
    a.set_title(title,loc='left',pad=14,fontsize=12,weight='bold')
a,b,c,d=ax.flat
for name,color,label in [('three',red,'3 axes'),('seven',gray,'7 axes'),('thirteen',teal,'13 axes')]:
    tab=[r for r in data('sky') if r['case']==name and r['polar']=='64']
    a.loglog([float(r['chi']) for r in tab],[float(r['tensorOverShear']) for r in tab],'-o',ms=4,color=color,label=label)
    tab=[r for r in data('signals') if r['case']==name and r['chi']=='0.4' and r['q']=='0.0']
    b.plot(np.arange(4),[1e6*float(r['apparentQ']) for r in tab],'-o',ms=5,color=color,label=label)
a.set(xlabel='Angular frequency × radius / light speed',ylabel='Tensor power / shear power',xticks=[.05,.1,.2,.4,.8,1.2],xticklabels=['.05','.1','.2','.4','.8','1.2'])
a.minorticks_off();a.legend(loc='lower right',frameon=False)
b.set(xticks=np.arange(4),xticklabels=['Ideal','+0.1%','+1%','0.01 rad'],ylabel='False scalar share (ppm)',xlabel='Drive error on one coordinate pair')
b.axhline(1,color=ink,ls='--',lw=1);b.text(.05,1.5,'1 ppm target',fontsize=9);b.legend(frameon=False,loc='upper left',ncol=3,fontsize=9)
b.set_ylim(-1,23)
rows=[r for r in data('evolution') if r['case']=='three' and r['q']=='0.0']
for key,label,col in [('fieldWork','Lost by rods',ink),('escaped','Escaped',teal),('inside','In transit',red)]:
    c.plot([float(r['time']) for r in rows],[float(r[key])*1e26 for r in rows],lw=1.8,label=label,color=col)
c.set(xlabel='Elapsed time in units of radius / light speed',ylabel='Energy × 10²⁶ (model units)')
c.set_ylim(0,76);c.legend(frameon=False,fontsize=9,loc="upper left",ncol=3)
for axis,col in [('z',teal),('x',gray)]:
    rows=[r for r in data('caps') if r['case']=='shear' and r['q']=='0.0' and r['axis']==axis]
    d.plot([float(r['degrees']) for r in rows],[float(r['fraction'])*100 for r in rows],'-o',ms=4,label=axis+' axis',color=col)
for y,txt in [(28.0176,'Vacuum threshold'),(54.6547,'Thermal threshold')]:
    d.axhline(y,color=red,lw=1.1,ls='--');d.text(5,y+1.8,txt,color=red,fontsize=9)
d.set(ylim=(0,62),xlim=(0,92),xlabel='Shear collection cone half-angle (degrees)',ylabel='Power inside the cone (%)')
d.legend(loc='lower right',frameon=False,fontsize=9)
fig.text(.058,.038,'A–C use a tensor field alone. D assumes perfect capture and coherent reuse. The thermal case has mean occupation 0.5.',fontsize=10,color=gray)
fig.savefig('summary.png',dpi=126)
