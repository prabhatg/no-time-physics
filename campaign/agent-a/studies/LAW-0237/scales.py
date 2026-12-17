"""Conditional estimates in proper units. No observational fit."""
import numpy as np
from math import pi,sqrt
from exact import al,ar,u,v
from model import p,background,symbol,functions,eigvalsh
c0,G,hc=299792458.,6.67430e-11,1.973269804593025e-7
M=2.435e27
b=.99
y=np.full(2,1/b)
x,rho,n0=background(1,-1,y)
print('Columns N time(L/R) Kmin Gmin scalar speeds^2 vector speeds^2 visible speed^2')
for N in [0,.1,1,10,1000,1e7]:
    w=1.e-6
    a=np.array([float(t.subs({u:N/(N+1),v:30*w})) for t in [al,ar]])
    args=(1,-1,y,1/a,rho+[N,0],rho/3+[w*N,0])
    assert max(abs(functions(*args)[0]))<1.e-12*(1+N)
    j,W,K,S=symbol(*args)
    if N==0:assert max(abs(1/a-n0))<1.e-12
    nums=[N,*a,eigvalsh(K)[0],eigvalsh(S)[0],*eigvalsh(S,K),*(b*(a+b)*W/(2*a*a*j)),(b/a[0])**2]
    print(' '.join('%.9g'%z for z in nums))
print('solar 5R seconds',5*6.957e8/c0)
print('m meV, lambda um, Lambda3 MeV, q=1e5 m/Lambda, T mean water/Sun/nuclear/high, vacuum proxy meV^4')
for meV in [6.3,13.4,15,20]:
    m=meV*1e-3
    lam=hc/m
    scale=(m*m*M*sqrt(p))**(1/3)
    def load(rho):return 8*pi*G*rho*(lam/c0)**2/(3*p)
    print(meV,lam*1e6,scale/1e6,m*1e5/scale,*[load(d) for d in [1000,1410,2.8e17,1e18]],10*meV**4/(64*pi*pi))
print('nominal old peak, q=1e5 m / Lambda3, light')
for m in [1.05810483e-19,1.36e-32,3.17e-28]:
    print(m,m*1e5/(m*m*M)**(1/3))
# Time-normalized L tensor coupled to a time-angular Hessian minor
def vertex(a,b,z,X,rr,det):
    D=a*z*b*b
    coupling=abs(X)*a*b*b/sqrt(2*D)*2*rr/det
    print('vertex coefficient and scale/Lambda3',coupling,coupling**(-1/3))
vertex(1,1,1,1,3*(1+p/(1-2*p)),9/(1-2*p))
vertex(.50490099,.990510054330, .991706929170,1.009489945670,4*.75609659415,16*130.31667804)
print('unit cubic benchmarks, old exterior Zsmall,Zlarge sqrt')
print(*np.sqrt(np.roots([1,-116.93664596762-2.926410380985,342.18840950417])/2))
print('unscreened short-range gravity / Coulomb for protons, electrons with proton')
for mass in [938.272e6,.511e6]:
    print((1+4*(1-p)/(3*p))*mass*938.272e6/(8*pi*M*M)*137.036)
