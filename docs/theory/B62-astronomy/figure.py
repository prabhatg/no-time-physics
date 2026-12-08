import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'svg.hashsalt':'b62-solar-flux','axes.spines.top':False,'axes.spines.right':False,'font.size':10})
fig,(a,b)=plt.subplots(1,2,figsize=(9,3.9),layout='constrained')
data=list(csv.DictReader(open('channels.csv')))
errs={(r['channel'],r['direction']):float(r['independent_sigma']) for r in csv.DictReader(open('uncertainties.csv'))}
err=lambda ch:[[errs[ch,'minus']],[errs[ch,'plus']]]
a.errorbar(sum(float(r['deposit_W_m2']) for r in data),2,xerr=err('deposit'),fmt='o',capsize=4,color='#3b628c')
a.errorbar(1360.8,1,xerr=.5,fmt='s',color='#b06b15')
a.errorbar(sum(float(r['neutrino_W_m2']) for r in data),0,xerr=err('neutrino'),fmt='o',capsize=3,color='#237165')
a.set(yticks=[0,1,2],yticklabels=['Escaping neutrinos','Observed light','Inferred pp heat'],xlabel='Equivalent energy flux at 1 au (W/m²)',xlim=(-30,1600),ylim=(-.5,2.5),title='Two carriers and the source heat')
w=list(csv.DictReader(open('orbital-witness.csv')))
b.plot([float(r['day_from_perihelion']) for r in w],[float(r['steady_elliptic_flux']) for r in w],color='#237165')
b.axhline(1,lw=1,ls='--',color='#7b8587')
b.set(xlabel='Days since perihelion',ylabel='Particle flux relative to its value at r = a',title='Steady source on the JPL orbit')
fig.savefig('solar.svg',metadata={'Date':None});plt.close(fig)
