"""Stationary work readout, independent event propagation and period-one twins."""
import numpy as np
from math import pi,cos
from scipy.integrate import quad
from scipy.optimize import brentq
from flint import arb,ctx
ctx.prec=128
def fmt(*v):return ' '.join('%.9g'%x for x in v)
def conv(x,y):
    z=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):z[i+j]+=a*b
    return z
def comb(a,b,j=8):
    p=[b/(2*(j-1))]*(j-1)+[-a/2]
    p=p+[1]+p[::-1]
    op=conv if isinstance(a,arb) else np.convolve
    q=op(p,p)
    z=op(q,p)
    t=op(z,p)
    k=arb.pi() if isinstance(a,arb) else pi
    return z[3*j]-1+a-b,t[4*j]+6/k**2*sum(t[4*j+i]/i**2 for i in range(1,4*j+1))-1
def root(a,j):return brentq(lambda b:comb(a,b,j)[0],0.,1.)
for j in [8,16,32,64]:
    a=brentq(lambda a:comb(a,root(a,j),j)[1],.1,.4)
    b=root(a,j)
    print('J A B L',j,fmt(a,b,1-a+b))
    if j==8:A,B=a,b
a=arb('.275','.025')
assert comb(a,arb('.36'))[0]>0 and comb(a,arb('.5'))[0]<0
for x,y,s in [('.25','.3711',-1),('.30','.47992',1)]:
    aa=arb(x)
    assert comb(aa,arb(y)-arb('.0001'))[0]>0 and comb(aa,arb(y)+arb('.0001'))[0]<0
    u=comb(aa,arb(y,'.0001'))[1]
    print('V-1 enclosure',x,u.str(8))
    assert s*u>0
def integral(f,x=0,y=1):return quad(f,x,y,epsabs=1e-12,epsrel=1e-12)[0]
def old(x,b):return (1+.3*(cos(2*pi*x)-3/pi**2)+b*(cos(4*pi*x)-3/(4*pi**2)))**.25
c=brentq(lambda b:integral(lambda x:old(x,b)**3)-old(0,b),-.4684,-.4682)
def twin(x):return 1-A*cos(2*pi*x)+B*sum(cos(2*pi*j*x) for j in range(2,9))/7
def measure(a,w,r,n=64,m=1):
    p=q=0.
    for i in range(n):
        p+=r**i
        t=w*integral(a,-1+2*i/m,-1+2*(i+1)/m)
        C,S=np.cos(t),np.sin(t)
        p,q=C*p-S*q,S*p+C*q
    return p*p+q*q
def cal(w,r,D):return 1/(1+r*r-2*r*np.cos(w*D))
def read(E,pair=False):
    r=.75
    z=((E-1-r*r) if pair else (1+r*r-1/E))/(2*r)
    return np.arccos(np.clip(z,-1,1))/.7,int(np.sum(abs(z)>1))
def score(e):
    u=np.mean(e**2)**.5
    return fmt(u,1.96*np.std(e**2,ddof=1)/(2*u*len(e)**.5)),int(np.sum(abs(e)>.01))
rng=np.random.default_rng(34521)
def noisy(z):return z*(1+.002*rng.normal(size=4096))
for name,a in [(str(x),lambda y,x=x:x) for x in [.7,1.,1.4,4.]]+[('old',lambda x:old(x,c)),('comb',twin)]:
    D=integral(a,-1,1)
    L=a(0)
    F=2*integral(lambda x:(1-x)*a(x)**3)/a(1)
    V=4*integral(lambda x:(1-x)**3*a(x)**4)
    if name in ('old','comb'):assert abs(F-1)+abs(V-1)<1e-10
    E=measure(a,.7,.75)
    T=measure(a,1.1,.5)
    assert abs(E/cal(.7,.75,D)-1)<2.1e-8 and abs(T/cal(1.1,.5,D)-1)<1e-11
    print(name,'D L F V drive target',fmt(D,L,F,V,E,T))
    d,clips=read(noisy(E))
    f=2*np.sqrt(rng.poisson(2048*F,size=len(d))/2048)
    for tag,x in [('energy',d),('flux',f)]:
        print(tag,'clips',clips if tag=='energy' else 0,'D L work RMS halfwidth fails',*sum((score(e) for e in (x/D-1,x/(2*L)-1,cal(1.1,.5,x)/T-1)),()))
    for pair in [False,True]:
        y=measure(a,256*.7 if pair else .7,.75,2 if pair else 64,256)
        x,n=read(noisy(y),pair)
        scale=1 if pair else 256
        print('pair' if pair else 'train','short L ideal clips RMS halfwidth fails',fmt(scale*read(y,pair)[0]/2),n,*score(scale*x/(2*L)-1))
