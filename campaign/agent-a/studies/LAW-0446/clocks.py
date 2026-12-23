"""Known summaries, no fitted H10 slope. Sign of u increases uphill."""
from math import sqrt,log,exp,cosh
import numpy as np
from scipy.special import ndtr,ndtri
from scipy.integrate import quad
def show(name,*v): print(name,*(f'{x:.10g}' for x in v))
def em(Z,A): return 1e-4*(-1.4+8.2*Z/A+7.7*Z*(Z-1)/A**(4/3))
p=.63/938.27
K={'Cs':2.83,'H':2.,'Sr':.06,'Yb':.31,'Yb+E2':1.,'Yb+E3':-5.95,'Hg+':-2.94,'Al+':.008}
B={n:2+k-p*(n in ['Cs','H']) for n,k in K.items()}
for n,b in B.items():show(n+' K,b,beta',K[n],b,2*b)
Ti=.90*em(22,48)+.06*em(13,27)+.04*em(23,51)
Pt=.90*em(78,195)+.10*em(45,103)
rock=(28*em(14,28)+32*em(8,16))/60
Earth=.32*em(26,56)+.68*rock
Moon=.02*em(26,56)+.98*rock
def pair(a,b,d):return d*(a-b)/(1+.5*d*(a+b))
show('charges Ti Pt Earth Moon',Ti,Pt,Earth,Moon)
sep=8*(-4.45e-10)
# Lange uses positive potential amplitude at perihelion. Map to signed u.
data=[
 ('E3/E2 inferred alpha',-14e-9,11e-9,lambda d:d),
 ('H/Cs absolute',.1e-6,1.4e-6,lambda d:d*(B['H']-B['Cs'])),
 ('Galileo',.19e-5,2.48e-5,lambda d:d*B['H']),
 ('GP-A',.05e-4,1.4e-4,lambda d:d*B['H']),
 ('MICROSCOPE',-1.5e-15,np.hypot(2.3,1.5)*1e-15,lambda d:pair(Ti,Pt,d)),
 ('INPOP17a',-38e-15,71e-15/3,lambda d:pair(Earth,Moon,d))]
def loglike(i,d,off=0):
    n,y,s,pred=data[i]
    t=(pred(d)+off)/s
    if i==1:
        a=abs(y/s*t)
        return -.5*t*t+a+log(1+exp(-2*a))-log(2)
    return y/s*t-.5*t*t
def stats(ids):
    I=sum((data[i][3](1e-16)/1e-16/data[i][2])**2 for i in ids if i!=1)
    width=I**(-.5)
    def f(t):return exp(sum(loglike(i,t*width) for i in ids))
    z=quad(f,-15,15,epsabs=1e-12)[0]
    assert abs(z/quad(f,-25,25)[0]-1)<1e-8
    show('I,width,lnBF2/0,BF0/uniform,99pct',I,width,sum(loglike(i,2) for i in ids),4/(width*z),2*ndtri(.99)*width)
for i,(n,y,s,f) in enumerate(data):
    show(n+' H10,y,s,lnBF2/0',f(2),y,s,loglike(i,2))
for title,ids in [('clock',range(4)),('composition only',range(4,6)),('all conditional',range(6))]:
    print(title)
    stats(ids)
# Keep the SEP failure of the metric scalar control, apart from direct charge.
show('SEP, lnBF vs GR and combined lunar prediction',sep,loglike(5,0,sep),data[5][3](2)+sep)
dnull=-sep/(Earth-Moon+.5*sep*(Earth+Moon))
show('cancel lunar at d, residual Ti-Pt',dnull,data[4][3](dnull))
show('geodetic, spin lnBF scalar/GR',0,-.5*((37.2/7.2)**2-(2/7.2)**2))
show('reference body adjustment using Earth beta H',2*(B['H']-Earth)/(1+2*Earth))
show('annual E3/E2 amplitude, Sr/Yb over 10m',2*6.95*1.65e-10,-.50*9.81*10/299792458**2)
show('Sr Yb eta, sensitivity',pair(em(38,87),em(70,171),2),abs(pair(em(38,87),em(70,171),2))/(2*ndtri(.99)))
show('maximum Sr/Yb beta under 1e-14 differential fall',.25*1e-14/(Pt-Ti-.5e-14*(Ti+Pt)))
# Excited vs ground for specified optical gaps
for name,A,Z,nu in [('Sr',87,38,429e12),('Yb',171,70,518e12)]:
    r=6.62607015e-34*nu/(A*1.66054e-27*299792458**2)
    show(name+' gap fraction, differential acceleration relative to bare field',r,2*r*(B[name]-em(Z,A)))
