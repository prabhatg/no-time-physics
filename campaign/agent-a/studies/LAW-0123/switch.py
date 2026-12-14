"""Exploratory fair static switch. Keep the failing fourth-only rival."""
import csv
from records import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
rows=[]
for E,shift in product((-.7,.6,1.1),range(3)):
    F=probabilities(4,E,shift)
    for rho,h in [(0,1),(0,-1),(.6,0)]:
        src=source(4,rho,h)
        a=score('a',src,F)
        b=score('b',src,F,'flip')
        check(a['completed'],b['completed'])
        balanced=(a['correct']+b['correct'])/(a['completed']+b['completed'])
        check(balanced,(1+V*a['mu'])/2)
        u=score('a',src,F,'lastD');v=score('b',src,F[::-1],'lastD')
        rival=(u['accuracy']+v['accuracy'])/2
        check(rival,(1+V*h)/2)
        rows.append(dict(E=E,shift=shift,rho=rho,h=h,base=a['accuracy'],flip=b['accuracy'],
            balanced=balanced,balancedLastD=rival,completion=a['completed']))
save('switch',rows)
with open('flux.csv') as f: raw=list(csv.DictReader(f))
fig,(l,r)=plt.subplots(1,2,figsize=(9.6,3.7),layout='constrained')
colors=['#155982','#c35b27','#8395a0']
for i,j in enumerate(('complete','revoked','reflection')):
    vals=np.array([[float(q[k]) for k in ('complete','revoked','reflection')]
        for q in raw if q['n']=='4' and q['shift']=='0' and q['E']=='0.6'])
    l.barh([1,0],100*vals[:,i],left=100*vals[:,:i].sum(axis=1),height=.48,label=j.capitalize(),color=colors[i])
    for y,row in zip([1,0],vals):
        l.text(100*(sum(row[:i])+row[i]/2),y,f'{100*row[i]:.1f}',ha='center',va='center',color='white',weight='bold',fontsize=9)
l.set(yticks=[0,1],yticklabels=['d = −1','d = +1'],xlim=(0,100),ylim=(-.7,1.5),xlabel='Incoming flux (%)',title='A spectator changes which records survive')
l.legend(loc='lower center',frameon=False,ncol=3,fontsize=8)
x=np.linspace(0,1,500)
for i,label in enumerate(('No shift','Left shift','Opposite shifts')):
    F=probabilities(4,shift=i)
    w=50*V*abs(F[0,2]-F[1,2])/sum(F[:,2])*np.sqrt(1-x*x)
    r.plot(x,50+w,label=label,c=colors[i]);r.plot(x,50-w,c=colors[i])
r.axhline(50,ls=':',color='black')
r.set(xlim=(0,1),ylim=(0,100),xlabel='Occupation distinguishability D',ylabel='Agreement on completions (%)',title='Allowed range for uniform tags')
r.legend(loc='lower center',frameon=False,ncol=3,fontsize=8)
for ax in (l,r):ax.spines[['right','top']].set_visible(False)
fig.savefig('selection.png',dpi=150)
print('balanced switch cases',len(rows))
