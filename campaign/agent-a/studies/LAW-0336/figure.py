from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','svg.hashsalt':'LAW0336','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'text.color':'#162e40','xtick.color':'#425a69','ytick.color':'#425a69'})
fig,ax=plt.subplots(1,3,figsize=(13,4.6))
navy='#123959';cyan='#007d75';red='#b74722'
for a in ax:
    a.set_axisbelow(True);a.grid(axis='y',color='#dde6ec');a.tick_params(length=0,pad=5)
Y=np.loadtxt('reserve.dat')
for a,r in zip(ax,[65536,262144]):
    a.axhspan(.95,1.05,color='#ddf0eb')
    for n,f,c,m in [(6,0,red,'s'),(192,1,navy,'o')]:
        x=Y[(Y[:,0]==r)&(Y[:,1]==n)&(Y[:,2]==f)]
        a.plot(x[:,4],x[:,6],c=c,marker=m,label=str(n)+' layers, trace',lw=1.8,ms=4)
        if n==192:a.plot(x[:,4],x[:,5],c=cyan,linestyle='--',label='192 layers, shear',lw=1.8)
    a.set(ylim=(.895,1.055),xticks=range(1,9),xlabel='Spatial wave number q',yticks=[.90,.95,1.,1.05])
    a.set_title('Density  '+format(r,','),loc='left',fontweight='bold',pad=12)
ax[0].legend(loc='lower left',fontsize=8,frameon=False)
a=ax[2]
a.set_title('Scatter of the full action',loc='left',fontweight='bold',pad=12)
stats=[line.split() for line in Path('hosts.log').read_text().splitlines() if line.startswith('sd ratio')]
x=np.array([1.,*[float(z[4]) for z in stats]])
bars=np.array([[float(z[5]),float(z[6])] for z in stats])
a.set_yscale('log');a.set_ylim(.15,550);a.set_yticks([.25,1,10,100]);a.set_yticklabels(['0.25','1','10','100'])
a.axhline(1,color='#7893a1',lw=1)
a.errorbar([1,2],x[1:],yerr=np.array([x[1:]-bars[:,0],bars[:,1]-x[1:]]),fmt='none',ecolor=navy,capsize=4)
a.scatter(range(3),x,c=[navy,red,cyan],s=50,zorder=3)
a.set_xticks(range(3),['Original','6 layers','192 layers'])
a.set_xlim(-.45,2.55);a.set_xlabel('Paired SD ratio, eight orders')
for i,j,s in [(0,1.5,'1.00'),(1,17,'150.4'),(2,.88,'0.465')]:a.text(i,j,s,ha='center',weight='bold',fontsize=9)
fig.subplots_adjust(left=.055,right=.98,top=.77,bottom=.22,wspace=.28)
fig.text(.025,.915,'A wider layer rule reduces scatter, with a density-dependent cost in accuracy',fontsize=16,weight='bold')
fig.text(.025,.045,'Green band marks ±5% of the Einstein action coefficient. The right panel shows separate fixed-count diamonds and 95% paired bootstrap intervals.',fontsize=9)
fig.savefig('results.svg',metadata={'Date':None})
svg=Path('results.svg')
svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
