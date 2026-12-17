"""Thermodynamic and count design tests, natural units except where specified."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from math import pi,sqrt,log,exp
M,m=2.435e27,.020
K=3*M*M*m*m/8
hc,hbar,J=1.973269804593025e-7,6.582119569e-16,1.602176634e-19
H=67.4e3/3.085677581491367e22*hbar
crit=3*M*M*H*H
Om,Or=.315,9.2e-5
def show(label,*args):print(label,*('%.10g'%v for v in args))
def rule(n):
    x,w=roots_legendre(n)
    return (x+1)/2,w/2
def factors(n,q):
    y,w=rule(n)
    a=1/1000001+(1-1/1000001)*y
    E=np.sqrt(Or+Om*a+(1-Or-Om)*a**4)/a**2
    t=w*(1-1/1000001)*a**2/E
    x=q*y
    er=np.sqrt((1+(a[:,None]*x)**2)/(1+x*x))
    return np.array([t@a,t@(er@(3*w*y*y)),sum(t)])
def rho(T,q,n=128):
    y,w=rule(n)
    e=np.sqrt(1+(q*y)**2)
    return m**4*q**3/(2*pi**2)*sum(w*y*y*e*np.exp(-m*e/T)/(-np.expm1(-m*e/T)))
show('H[eV] crit[eV4] K M4 nuPlanck',H,crit,K,M**4,M**4/K)
for q in [1,10,50]:
    Q=m*q
    f=factors(192,q)
    assert max(abs(f-factors(96,q)))<1e-10 and f[0]<f[1]<f[2]<1/3
    src=m*m*Q**3/(48*pi*pi)
    watts=src*J/(hc**3*hbar)
    B=crit*H/src
    nu=B/f[1]
    R=nu*K
    show('Q P[eV5] W/m3 HubbleNu',Q,src,watts,B)
    show('radiation exact dust, nu limit, 1pct',*f,nu,.01*nu)
    show('R R^1/4 maxRMS[fixed law] eV4',R,R**.25,3.314e-11*sqrt(R/M**4))
    T=brentq(lambda T:rho(T,q)/crit-1,.0001,.03,xtol=1e-15)
    assert abs(rho(T,q,256)/crit-1)<1e-9
    # Equal integrated initial injection implies common gamma=src*nu/rho(T).
    show('Tcrit[eV] Tcrit[K] nuMax gamma<.01m initial-power match',T,T/8.617333262e-5,.01*m*crit/src)
    show('thermal ratio at 1meV',rho(.001,q)/crit)
    show('lab nu ceiling for complete capture',1e-11*8960/watts)
    if q==1:
        show('I_nu cosmos at 1pct and lab at 10pW/kg',1/(.01*nu)**2,(watts/(8960*1e-11))**2)
        for N in (100,1e4,1e8,1e10):
            T=(24*N/(pi*R))**.25
            show('N T[s] light distance[m] I_nu at cap',N,T*hbar,T*hc,N/nu**2)
        for C in (1e8,1e10):
            show('C Hmax Hmax/m efficiency(today)',C,(R/C)**.25,(R/C)**.25/m,C*H**4/R)
        show('visibility ratio regional v and FI Bernoulli log nu',v:=exp(-(sqrt(110)-sqrt(90))**2),v*v*log(v)**2/(1-v*v))
        show('Planck fraction allowed, rms density relative ceiling for unit marks',R/M**4,sqrt(R/M**4))
        show('required tag cell length [m], edge/cutoff',hc*(100/R)**.25,Q*(100/R)**.25)
        show('mean per cubic cutoff per inverse cutoff time, critical',R/Q**4)
