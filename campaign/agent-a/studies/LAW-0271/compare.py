from pathlib import Path
from scipy.optimize import brentq
from scipy.integrate import simpson
import numpy as np
def read(path):return np.loadtxt('response/'+path).T
def row(tag,*a):print(tag,*['%.8g'%x for x in a])
def fits():
    entries=Path('response/stats.log').read_text().splitlines()[1:]
    return {l.split()[0]:np.array(l.split()[1:],float) for l in entries if len(l.split())==12 and l.startswith(('fine','late','base','larger','other','vac'))}
f=fits()
print('tag c2 measuredOmega predictedOmega trace_obs bare pole impliedM2 Jpole held_damping_energy_ratio Z_stat')
for tag,label in [('base640','base640'),('fine640','fine640'),('fine1600','fine1600'),('late4800','fine4800')]:
    k,a,r,n=np.loadtxt('inverse/inputs/'+label+'.dat').T
    r[0]+=a[0];a[0]=0
    r=r/(r.sum()+a.sum())
    mass=f[tag+'k0'][2]**2
    K,_,omega,d=f[tag+'k3'][:4]
    t,j,A,B,E,w,er,re,im,*_=read(tag+'k0.flow')
    b=t>=32
    T=1-3*simpson(w[b],x=t[b])/32
    def trace(m):return np.sum(r*m/(m+k*k))
    fit=brentq(lambda m:trace(m)-T,1e-6,1e3)
    J=sum(r*np.sqrt(mass/(mass+k*k)))
    row(tag,(omega**2-mass)/K**2,omega,np.sqrt(mass+K**2),T,trace(1),trace(mass),fit,J,np.exp(-128*d),np.hypot(re[-1],im[-1]))
print('tag c_squared frequency_error')
for tag,m in [('larger640','4'),('other640','3'),('vac0','3')]:
    mass=f[tag+'k0'][2]**2
    K,_,omega,d=f[tag+'k'+m][:4]
    row(tag,(omega**2-mass)/K**2,omega-np.sqrt(mass+K**2))
