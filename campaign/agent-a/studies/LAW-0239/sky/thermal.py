"""Photon plus thermal e+/e- plasma. Energies in MeV. No fitted observational errors."""
import numpy as np
from scipy.integrate import quad_vec
from scipy.optimize import brentq
from math import sqrt, pi, exp
M=2.435e21
hc=1.973269804593025e-13  # MeV m
me=.511
def gas(T,tol):
    z=me/T
    def terms(u):
        e=sqrt(u*u+z*z)
        t=exp(-e)
        f=t/(1+t)
        return u*u*f*np.array([e,u*u/(3*e),z*z/e,e*e*(1-f),z*z*(1-f)])
    v,err=quad_vec(terms,0,np.inf,epsabs=tol*1.e-4,epsrel=tol)
    rho,P,trace,C,Q=T**4*(pi**2/15*np.array([1,1/3,0,4,0])+2/pi**2*v)
    s=(rho+P)/C
    assert abs(Q/C-(1-3*s))<1e-12
    assert abs(trace/(rho-3*P)-1)<1e-9
    B=3*s*Q/(4*trace)
    return np.array([rho,P,trace,C,Q,s,B])

def readings(table,k):
    rho,P,trace,C,Q,s,B=table
    q=1+trace/(4*k**4)
    r=(q-1)/q
    D=1+B*r
    ce=(s+B*r/3)/D
    H=q**.25*sqrt(1-r*trace/(8*rho))/D
    # cross-check from the Einstein stress
    E=q*rho-k**4*(q-1)**2/2
    assert abs(H-sqrt(E/rho)/q**.25/D)<1e-12*H
    assert H>0 and 0<s<=ce<=1/3
    return H,q**.25,ce

def thresholds(t):
    root=lambda a,b,c:brentq(lambda k:readings(t,k)[0]-c,a,b,xtol=1.e-14)
    u=(t[2]/4)**.25
    # At k=u, r=.5.
    assert readings(t,u)[0]<.99
    k0=root(u*1.e-5,u,1.)
    return np.array([k0,root(u,u*100,.99)])
Tset=[.05,.1,.2,.5,1,2,5,10]
Kset=[.1,.5,1,2,10,100]
print('T trace/rho c2 B Kquarter at H=GR Kquarter floor at 1% H/H_GR rows for k =',*Kset)
tab={}
bounds=[]
for T in Tset:
    ta,tb=gas(T,1e-9),gas(T,1e-12)
    assert np.max(abs(ta/tb-1))<1e-9
    assert np.max(abs(thresholds(ta)/thresholds(tb)-1))<1e-9
    tab[T]=tb
    rho,P,trace,C,Q,s,B=tb
    vals=np.r_[T,trace/rho,s,B,thresholds(tb),[readings(tb,k)[0] for k in Kset]]
    print(' '.join('%.10g'%v for v in vals))
    bounds.append(thresholds(tb)[1])
k=max(bounds)
assert all(.99-1.e-12<=readings(tb,k)[0]<=1.01 for tb in tab.values())
print('thermal k floor, kJ^-1 meters, 2pi/kJ meters',k,M*hc/sqrt(8)/k**2,2*pi*M*hc/sqrt(8)/k**2)
print('Kquarter, T, H/H_GR, GW distance normalization, c_eff^2')
for v in [thresholds(tab[1])[0],k]:
    for T in [.1,1,2,10]:
        print(' '.join('%.10g'%x for x in [v,T,*readings(tab[T],v)]))
# Conditional cancellation and solution branches. The 1 and 10 pair overlaps.
def below(t):
    u=(t[2]/4)**.25
    return [brentq(lambda k:readings(t,k)[0]-target,u*1.e-6,u) for target in [1.01,.99]]
assert below(tab[1])[1]<bounds[Tset.index(1)]<below(tab[10])[0]<below(tab[10])[1]
assert below(tab[2])[1]<below(tab[10])[0]<below(tab[10])[1]<bounds[Tset.index(2)]
print('narrow small-K windows at 1, 2, 10',below(tab[1]),below(tab[2]),below(tab[10]))
