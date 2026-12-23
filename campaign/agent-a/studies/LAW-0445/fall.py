"""Known summary data. Charges from the fixed representative isotopes in supplement.md."""
from math import sqrt,log,exp
from scipy.integrate import quad
from scipy.special import ndtr,ndtri
import numpy as np
def show(name,*v): print(name,*(f'{x:.10g}' for x in v))
H,n=1.00782503223,1.00866491606
# Neutral atomic masses, NIST relative atomic mass, neutron CODATA 2022.
masses={'H':(1,1,H),'He':(2,4,4.00260325413),'Be':(4,9,9.012183065),
        'O':(8,16,15.99491461957),'Al':(13,27,26.98153853),
        'Si':(14,28,27.97692653465),'Ti':(22,48,47.94794198),
        'V':(23,51,50.94395704),'Fe':(26,56,55.93493633),
        'Rh':(45,103,102.9054980),'Pt':(78,195,194.9647917)}
f={name:(Z*H+(A-Z)*n-m)/m for name,(Z,A,m) in masses.items()}
f['Ti-alloy']=.9*f['Ti']+.06*f['Al']+.04*f['V']
f['Pt-alloy']=.9*f['Pt']+.1*f['Rh']
rock=(28*f['Si']+32*f['O'])/60
def core(t): return t*f['Fe']+(1-t)*rock
f['Earth'],f['Moon'],f['Sun']=core(.32),core(.02),f['He']*.25
for name,x in f.items():show(name,x)
def response(A,B,S):
    return f[S]*(f[A]-f[B]),.5*f[S]*(f[A]+f[B])
links=[('Ti-alloy','Pt-alloy','Earth'),('Be','Ti','Earth'),('Earth','Moon','Sun')]
C,U=np.array([response(*j) for j in links]).T
y=np.array([-1.5,30.,-38.])*1e-15
s=np.array([np.hypot(2.3,1.5),180.,71./3])*1e-15
def eta(g): return g*C/(1+g*U)
def lr(g):
    d=eta(g)/s
    return (y/s)*d-.5*d*d
for j,names in enumerate(links):
    show('/'.join(names)+' eta z_GR log_B_unit_GR I shift99',eta(1)[j],y[j]/s[j],lr(1)[j],
         (C[j]/s[j])**2,2*ndtri(.99)*s[j]/abs(C[j]))
    assert lr(1)[j]<-1e10
for other in [('Ti','Pt','Earth'),('Be','Ti-alloy','Earth')]:
    c,u=response(*other)
    show('/'.join(other),c/(1+u))
for iron,moon in ((.25,.05),(.4,0.)):
    E,M=core(iron),core(moon)
    show('changed terrestrial and lunar fractions',iron,moon,E*(f['Ti-alloy']-f['Pt-alloy'])/(1+.5*E*(f['Ti-alloy']+f['Pt-alloy'])),f['Sun']*(E-M)/(1+.5*f['Sun']*(E+M)))
# Quasistatic correction for fixed particle content, geometry and radius.
def sensitivity(F):
    q=-F
    qp=q-q*q
    return q+2*q*qp/(1+q*q)
for name in ('Earth','Moon'):
    show(name+' coefficient of signed binding fraction for acceleration relative to leading value',
         -f['Sun']*sensitivity(f[name])/(1+f[name]*f['Sun']))
def stats():
    info=sum((C/s)**2)
    sc=1/sqrt(info)
    show('GR chi2, unit ln BF vs GR, shared I, width',sum((y/s)**2),sum(lr(1)),info,sc)
    likelihood=lambda g:exp(sum(lr(g)))
    for limit in [1.,1e-8]:
        # Integrate in units of local sigma, use <= 20 for negligible tail.
        integ=lambda t:likelihood(sc*t)
        Z=quad(integ,0,min(20.,limit/sc),epsabs=1e-13)[0]*sc/limit
        check=quad(integ,0,min(35.,limit/sc),epsabs=1e-13)[0]*sc/limit
        assert abs(Z/check-1)<1e-9
        show('uniform upper, BF GR/free',limit,1/Z)
    Z=quad(lambda t: likelihood(exp(t)),log(1e-14),0,epsabs=1e-12)[0]/log(1e14)
    show('log prior BF GR/free',1/Z)
    show('joint threshold for 99pct and power at g=1e-9',2*ndtri(.99)*sc,ndtr(1e-9/sc-ndtri(.99)))
stats()
s[-1]=71e-15
print('wider lunar error')
stats()
show('power-law scale in um, 2004 and 2007',.0036/.000394510531,.00045/.000394510531)
