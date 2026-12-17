import numpy as np
from math import pi,exp,sqrt
from scipy.special import roots_legendre
from functools import lru_cache
m=9059.; a=.06; M=2.435e18; f=sqrt(M*.938272)
D0=m*m*f*f/32; H0=sqrt(D0/3)/M
A0=m**3/(32*pi*f*f)
def margin(t):return 4*pi*pi*106.75/30*t**4*H0/D0
def pole(q,t):
    d=(q*q-m*m)/(2*m)
    p=sqrt(max(0,d*d-t*t/4))
    return 12*A0*(q/m)**2*(2*p/m)*(2*d/m+.5*(t/m)**2)*(1/(1+exp(min(d/t,700)))-1/(1+exp(min((d+m)/t,700))))
@lru_cache(None)
def mesh(q,n=48,l=.3,u=.65):
    # allowed light energy x and gluon energy y in the plasma rest frame
    z,w=roots_legendre(n)
    b=(q*q-m*m)/2
    pts=[l*q,u*q]
    for end in (l*q,u*q):
        for k in (1,2):pts.append((b-m*end)/(m+k*end))
    out=[]
    for low,hi in zip(sorted(pts),sorted(pts)[1:]):
        if low<l*q or hi>u*q:continue
        x=((hi-low)*z+hi+low)[:,None]/2
        yl=np.maximum((b-m*x)/(m+2*x),l*q)
        yh=np.minimum((b-m*x)/(m+x),u*q)
        if np.all(yh<=yl):continue
        y=((yh-yl)*z+yh+yl)/2
        A=b-m*(x+y)
        B=A+m*y
        K=(q*q-m*m)*m*m*(2*x*y-A)/(A*B**2)+2*(m*y)**2/(A*B)
        assert np.all((A<=2*x*y)&(A>=x*y)&(yh>=yl)&(K>0))
        wt=w[:,None]*w*(hi-low)*(yh-yl)/4
        out.append((x+0*y,y,wt*K))
    return [np.concatenate(t).flatten() for t in zip(*out)]
def hard(q,t,n=48,l=.3,u=.65,h=1):
    x,y,w=mesh(q,n,l,u)
    d=np.exp(-x/t);g=np.exp(-y/t);r=exp(-m/t)
    return (h*q/f)**2*a/(2*pi**2*m)*(w@(d*g*(1-r)/((1+d)*(1-g)*(1+r*d*g))))
if __name__=='__main__':
    print('Q T cut/margin halfOrder narrowCut pole/margin cut/[(Q/f)^2 T] margin')
    for q in (60000.,65000.,90000.):
        assert hard(q,m,h=0)==0
        for t in (6000.,8000.,m,11000.,15000.,18000.,30000.):
            c=hard(q,t); p=hard(q,t,24)
            assert abs(p/c-1)<1e-6
            print(int(q),int(t),*['%.8g'%b for b in (c/margin(t),p/margin(t),hard(q,t,48,.35,.60)/margin(t),pole(q,t)/margin(t),c/((q/f)**2*t),margin(t))])
