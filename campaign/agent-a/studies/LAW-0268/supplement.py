"""Additional convergence stresses. Run from the study root, no refitting."""
import os,contextlib,runpy,io
import numpy as np
os.chdir('cmb')
with contextlib.redirect_stdout(io.StringIO()):
    env=runpy.run_path('evidence.py')
score,predict,delay=map(env.get,('score','predict','delay'))
os.chdir('..')
def load(n,t='log'):
    return np.loadtxt('lattice/'+n+'.'+t)
def report(n,*vals):
    print(n,*['%.7g'%x for x in vals])
for names,early in [('fall resolve deep',False),('base fine late long',True),('only',True)]:
    p=np.array([load(n)[3] for n in names.split()])
    B=score(.33,.01,n=144,early=early)/score(p,None,n=144,early=early)
    report(names+' radBF',*B[-2:])
for n in ['fall','resolve','deep','base','long','only','extend']:
    w=load(n)[3]; off=np.log(2) if n in ('base','long','only') else 0.
    s=delay(np.log(1e8)-off,w)+off/12
    p,ns,a=predict(s)[:3]
    R=np.exp((.1874414-off/12)/delay(1.,w))
    report(n+' if frozen w s N power tilt running RmaxAfterLaunch',w,s,33.0203971-s,p,ns,a,R)
for n in ('fall','resolve','deep'):
    lo,hi,num,pwr,_,_=load(n,'gw').T
    pk=pwr.argmax()
    band=(lo>.28650)&(hi<1.28403)
    assert band.sum()==6
    report(n+' peakMHz modes peakOmegaH2 integralBand',267.33*np.sqrt(lo[pk]*hi[pk]),num[pk],pwr[pk]*1.606e-5/.25,pwr[band].sum()*1.606e-5)
# Dynamics at common delays after onset, coarse interpolation.
for n in ('fall','resolve','deep','extend'):
    a=np.loadtxt('lattice/'+n+'.csv',delimiter=',')
    t=a[:,0]-load(n)[0]
    z=np.linspace(208,288,161)
    assert t[-1]>=288
    report(n+' coarse post-onset w angle',*[np.trapezoid(np.interp(z,t,a[:,j]),z)/80 for j in (2,4)])
