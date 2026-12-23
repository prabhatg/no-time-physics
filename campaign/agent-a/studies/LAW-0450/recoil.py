"""Frozen summaries and mass proxies. No raw event fit."""
from math import sqrt,log,log1p,hypot
import numpy as np
from scipy.special import ndtri
from scipy.constants import G,c,hbar,physical_constants
def say(label,*v):
    print(label,*(f'{x:.10g}' for x in v))
H,n=1.00782503223,1.00866491606
m={'Be':(4,9,9.012183065),'O':(8,16,15.99491461957),'Al':(13,27,26.98153853),
   'Si':(14,28,27.97692653465),'Ti':(22,48,47.94794198),'V':(23,51,50.94395704),
   'Fe':(26,56,55.93493633),'Rh':(45,103,102.9054980),'Pt':(78,195,194.9647917),
   'Rb85':(37,85,84.9117897379),'Rb87':(37,87,86.909180528),'Cs':(55,133,132.905451957)}
F={s:(Z*H+(A-Z)*n-mass)/mass for s,(Z,A,mass) in m.items()}
F['Ta']=.90*F['Ti']+.06*F['Al']+.04*F['V']
F['Pa']=.90*F['Pt']+.10*F['Rh']
rock=(28*F['Si']+32*F['O'])/60
F['Earth']=.32*F['Fe']+.68*rock
F['Moon']=.02*F['Fe']+.98*rock
f={s:x/(1+x) for s,x in F.items()}
for s,x in f.items():say('mass share '+s,x)
def eta(a,b,k):return k*(f[a]-f[b])/(1+.5*k*(f[a]+f[b]))
cases=[('Ta','Pa',-1.5e-15,hypot(2.3,1.5)*1e-15),('Be','Ti',.3e-13,1.8e-13),
       ('Earth','Moon',-3.8e-14,7.1e-14/3),('Rb85','Rb87',1.6e-12,hypot(1.8,3.4)*1e-12)]
I=score=0
for a,b,y,s in cases:
    v=eta(a,b,-1)
    z=(v-y)/s
    lr=.5*((y/s)**2-z*z)
    D=f[a]-f[b]
    I+=(D/s)**2
    score+=y*D/s**2
    say(a+'-'+b+' eta z lnBF10 sigma_k',v,z,lr,s/abs(D))
    assert abs(v)>2e-9 and lr < -1e6
mu=score/I
sd=1/sqrt(I)
lim=abs(mu)+ndtri(.975)*sd
say('fall local Fisher mean sigma conservative95',I,mu,sd,lim)
y,s=2.332412717,.434207561
def ppb(k):
    return 1e9*(log1p(k*f['Cs'])-log1p(k*f['Rb87']))
q=np.expm1(y*1e-9)
kn=q/(f['Cs']-(1+q)*f['Rb87'])
assert abs(ppb(kn)-y)<1.e-8
for mapping,v in [('rest',ppb(-1)),('inertial',0.)]:
    say(mapping+' ppb z lnBF10',v,(v-y)/s,(y*y-(y-v)**2)/(2*s*s))
say('counterfactual k_needed eta_TiPt max_ppb_fall95',kn,eta('Ta','Pa',kn),max(abs(ppb(i*lim)) for i in [-1,1]))
say('Rainville shift z lnBF10',1,(1+1.4e-7)/4.4e-7,.5*((1.4/4.4)**2-((1+1.4e-7)/4.4e-7)**2))
# Inverse alpha measurements in 10^-9 offsets from 137.035999000
a=np.array([46.,206.,163.])
sigma=np.array([27.,11.,15.])
weights=1/sigma**2
mean=a@weights/weights.sum()
chi=((a-mean)**2)@weights
say('inverse alpha offset mean chi2_2dof',mean,chi)
say('pulls Cs-e Rb-e Cs-Rb',*[(a[i]-a[j])/hypot(sigma[i],sigma[j]) for i,j in [(0,2),(1,2),(0,1)]])
# A differential optical gap treated as a pinned q source, not a mass conversion.
gap=2*np.pi*hbar*429228004229874
m0=gap/c**2
strength=G*m0**2/(hbar*c)
say('optical C, conditional emission scale per s before DOS',strength,strength*gap/hbar)
T=13.
# Conservative upper bound using dimensionless Brillouin cube inside ball, omega >= 2|k|/pi.
# 1-cos <= min(omega²T²/2,2), split at |k|=1/T in cell units.
t=T*gap/hbar
bound=4*np.pi*strength/(4*np.pi**2)*(np.pi/2)**3*(.25+2*log(np.pi*sqrt(3)*t))
say('pinned diagonal optical chi upper',bound)
say('Li beta 0.338 dilation discrepancy',1/sqrt(1-.338**2)-1)
say('Al corrected H12 per s',2*224952006/6.582119569e-16*np.sin((2*np.pi*6.582119569e-16*1121.015e12)/(2*2.51326331e10))**2)
# Illustration only. Pretend one optical gap is the entire elementary bond.
rate=.5*strength/sqrt(.75)*gap/hbar
tau=13.
delta=bound+.5*tau*rate
say('pinned optical rate ceiling, log loss estimate, fraction H12, first order time shift',
    rate,delta,delta/(tau*276.619774),delta*tau)
# Spectroscopy/recoil closure target for 87Sr.
mass=86.9088775
fSr=(38*H+49*n-mass)/(38*H+49*n)
say('Sr f, SD for size .01 power .99, factor over .2',fSr,fSr/(2*ndtri(.99)),.2*2*ndtri(.99)/fSr)
