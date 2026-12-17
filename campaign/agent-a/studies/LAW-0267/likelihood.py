"""Conditional scores only. Propagate an explicit common nuclear nuisance.
Synthetic range forecasts condition on the same held scalar spectrum and beta."""
from math import *
from scipy.special import ndtr
from scipy.integrate import quad
import numpy as np
G=1555848.307
m=9059.320649
f=sqrt(2.435e18*.938272)
H=G*G/(sqrt(3)*2.435e18)
def show(k,*v):print(k,*['%.10g'%x for x in v])
def logp(tau):
    exposure=sum((a+b)*(l+h)*.01 for a,b,l,h in zip(
    [92.1,49.1,31.9,199.5],[19.3,10.3,6.7,41.8],
    [18.3,16.6,18.7,18.2],[20.,19.4,20.3,19.2]))
    v=exposure*1e9*10*6.02214076e23/18.01528/tau
    s=(.015**2+.020**2+.025**2)/.159**2
    return -v/(1+2*v*s)-log(1+2*v*s)/2
def ls(g,tau,dn):
    return logp(tau)-.5*((g/.25)**2+(dn/.1)**2+((2.10255241-2.1)/.021)**2+((.96526525-.965)/.001)**2)
def length(chi,linear):
    L=197.32698e-12*f/(chi*.001)**2
    return L/sqrt(1-linear*(.14962835750*(75.5/chi)**2)**2)
def lr(x,sig):
    def integ(b):
        return quad(lambda u:exp(-.5*((length(u,b)-x)/sig)**2),75,76,epsabs=1e-12)[0]
    return integ(True)/integ(False)
parent=3.0655907413e35;hybrid=4.40352e35
show('SK log parent hybrid',logp(parent),logp(hybrid))
for q in [.0,.04136346,.11260338]:
    base=ls(-.13952377377,parent,q)
    alt=ls(.13299334,hybrid,q)
    show('expResidual baseline hybrid logL BF_hybrid sterile',q,base,alt,exp(alt-base))
    for n in [2,36]:
        show('assignmentCount conditional BFpaired/mirror',n,(1+exp(alt-base))/n)
for prec in [.2,.1,.05]:
    for x in [52.32466,52.92042]:
        show('range precision BFlinear/static',x,prec,lr(x,prec))
show('range delta sigma3 sigma5',*(.59576174/n for n in (1,3,5)))
for g in [106.75,187.25]:
    show('g Tinstant TmaxEnd',g,*[G*(30*p/(pi*pi*g))**.25 for p in [1,1.e-8]])
show('mirror width q',9*(9*100000**2+12*30000**2+2*1100**2)*m/(8*pi*f*f*H))
show('period GeV^-1 seconds omegaInvGeV length um',7.86329028/m,7.86329028/m*6.582119569e-25,1/(.35*m),2*pi*197.32698e-12/(.35*m))
show('L shell density',(.35*m)**3/(2*pi**2))
# Sterile polynomial mirror with identical endpoint spectra
from sympy import symbols,log as ln,diff,limit,simplify
z,l=symbols('z l',positive=True)
r=(1-z/2-z*z/2)**2
w=lambda x:-x*x*(ln(x)+l)
for label,y in [('linear',z),('mirror',r),('sum',r),('monotone',z*(3+z)**2/16)]:
    V=w(y)+(w(z) if label=='sum' else 0)
    a,b,c,d=[limit(fn,z,p,dir=di) for fn in [V,diff(V,z)] for p,di in [(0,'+'),(1,'-')]]
    I=simplify(2*(a-b)+c+d)
    print(label,a,b,c,d,I)
    if label=='sum':assert I==0 and a==b
    if label=='monotone':assert I.subs(l,-1.5)==0
# Corrected B #573. EDM stress treated as an upper-limit acceptance with a shared J.
j0=.0755**4*1e-10*sqrt(6)*2.435e18/(4*f)
for width in [1e-6,1e-5,1e-3]:
    arr=[]
    for name,gap,tau,pole in [('linear',-.13952377,parent,.1496283575),('pairedRefit',.13299334,hybrid,0),('mixed',.001332740058,5.900972911e35,0)]:
        z=exp(ls(gap,tau,-.0874414))*min(1,j0*(1-pole**2)/width)
        arr.append(z)
        show(name+' Jhalf evidence BFvsLinear',width,z,z/arr[0])
show('expansion_tolerance allRad vs dustRem',-.0874414,log(1.17)-.0874414)
for tau in [parent,hybrid,5.900972911e35]:
    show('tau lnP0',tau,logp(tau))
for delta in [0.,.01,.03]:
    offset=log(1.e8)*(1/(4-delta)-.25)
    show('trace offset nsHeld conditional BFvsZeroShift',delta,offset,.96526525,exp(-.5*((offset-.0874414)/.1)**2))
