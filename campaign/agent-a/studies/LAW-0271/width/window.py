"""Finite observation interval and line-shape rivals."""
from pathlib import Path
from scipy.optimize import least_squares
from scipy.integrate import quad
import numpy as np
def row(k,*x):print(k,*('%.7g'%v for v in x))
def model(t,z,w,d,p=0):return z/w*np.sin(w*t+p)*np.exp(-d*t)
def fit(tag):
    t,g,*_=np.loadtxt('../response/'+tag+'.trace').T
    def solve(start,end,phase):
        keep=(t>=start)&(t<=end)
        guess=[1,n[2],.001]+[0]*phase
        pars=least_squares(lambda b:model(t[keep],*b)-g[keep],guess,xtol=1e-12,gtol=1e-12,ftol=1e-12).x
        pred=model(t,*pars)
        def err(mask):return np.linalg.norm((pred-g)[mask])/np.linalg.norm(g[mask])
        return np.r_[pars[:3],pars[3] if phase else 0,err(keep),err(~keep) if not all(keep) else 0]
    checks=[(0,T) for T in (24,32,40,48,64)]+[(a,64) for a in (8,16)]
    results=np.array([solve(a,b,p) for a,b in checks for p in [0,1]])
    ref=results[2]
    assert abs(ref[2]-n[3])<1e-7 and abs(ref[1]-n[2])<1e-7
    if tag.startswith('vac'):assert abs(results[:,2]).max()<1e-9
    z,w,d=ref[:3]
    def side(y):
        # Zero padding refines the display grid only.
        H=np.fft.rfft(y*np.sin(np.pi*t/t[-1])**2,n=8192)
        r=2*np.pi*np.fft.rfftfreq(8192,.25)
        S=abs(H)**2
        return S[abs(r-w)>2*np.pi/t[-1]].sum()/S.sum()
    if tag.startswith('late'):
        for (a,b),pars,extra in zip(checks,results[::2],results[1::2]):
            row('interval',a,b,*pars[:3],*extra[:4])
    row(tag,w,d,results[:,2].min(),results[:,2].max(),results[:,1].min(),results[:,1].max(),
        side(g),side(model(t,z,w,d)),np.linalg.norm(model(t,1,w,d)-g)/np.linalg.norm(g))
    return w,d
def rival(w,d):
    # Undamped oscillators with a positive weight normalized to one.
    def weight(v):return (4*d*v*v/np.pi)/(((v-w)**2+d*d)*((v+w)**2+d*d))
    def moment(v):return weight(v)/v if v else 0
    assert abs(quad(weight,0,np.inf,epsabs=1e-10,limit=600)[0]-1)<1e-9
    def value(t):
        h=quad(moment,0,np.inf,weight='sin',wvar=t,epsabs=1e-10,limit=600,limlst=500)[0]
        return h-model(t,1,w,d)
    error=max(abs(value(t)) for t in [1,8,16,32,48,64])
    assert error<1e-8
    fraction=quad(weight,max(w-.1,0),w+.1)[0]
    row('positive_mixture',w,d,fraction,int(error<1e-8))
summary=Path('../response/stats.log').read_text().split('fd ')[0]
print('tag freq gamma gamma_min gamma_max omega_min omega_max side_data side_pole unit_Z_error')
print('interval start end Z omega gamma Zp omegap gammap phase')
for line in summary.splitlines()[1:]:
    name,*v=line.split()
    n=list(map(float,v))
    if name in ('base640k0','fine640k0','fine1600k0','larger640k0','other640k0','late4800k0','late4800k1','late4800k3','half','base640k3','vac0k0','vac0k3'):
        w,d=fit(name)
        if name.startswith('late'):rival(w,d)
