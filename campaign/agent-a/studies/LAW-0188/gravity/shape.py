"""Exact radial/angular quantile coupling on the centered 4D diamond."""
import numpy as np
from common import relation
R=.7
probes=[('u+',.36,0.),('u-',-.36,0.),('v+',0.,.18),('v-',0.,-.18)]
def tail(x):
    a=np.maximum(x-R,0.)
    return 4*(R**3*a**3/3+3*R**2*a**4/4+3*R*a**5/5+a**6/6)
def params(u,v):
    b=2*(u/15+2*v/5)
    return b,1+b*R*R,b*(1-R*R)/tail(1.)
def invert(F,y):
    lo=np.zeros_like(y)
    hi=np.ones_like(y)
    for _ in range(48):
        mid=(lo+hi)/2
        small=F(mid)<y
        lo=np.where(small,mid,lo)
        hi=np.where(small,hi,mid)
    assert abs(F(mid)-y).max()<1e-12
    return mid
def split(P):
    t=P[:,0]-1
    r=np.linalg.norm(P[:,1:],axis=1)
    return abs(t)+r,t,r
def distort(P,u,v):
    old,t,r=split(P)
    b,n,c=params(u,v)
    def Fs(s):return (s**4+b*s**6-c*tail(s))/n
    assert abs(Fs(R)-R**4)+abs(Fs(1)-1)<1e-13
    s=invert(Fs,old**4)
    w=1-c*np.maximum(s-R,0.)**2
    def Fy(y):return y**3*(w+2*s*s*(u*(1-1.5*y+.6*y*y)+.6*v*y*y))/(w+1.5*b*s*s)
    y=invert(Fy,(r/old)**3)
    Q=np.column_stack([1+np.sign(t)*s*(1-y),P[:,1:]*(s*y/r)[:,None]])
    assert np.array_equal(split(Q)[0]<R,old<R)
    return Q,relation(Q)
def geometry(u,v):
    from scipy.integrate import quad
    b,n,c=params(u,v)
    A=np.sqrt((1+2*v*R**2)/n)
    V=quad(lambda r:3*r*r*((1+2*v*R*R*r*r)/n)**.75,0.,1.)[0]
    return np.array([A,V,A-2*V/3])
if __name__=='__main__':
    from shared import get
    p,_=get(4,512,0)
    z,_=distort(p,0.,0.)
    assert np.max(abs(p-z))<1e-11
    for label,u,v in probes:
        _,n,c=params(u,v)
        lower=(1+2*min(u,v,0.)-max(c,0.)*(1-R)**2)/n
        assert lower>0
        print(label,'density lower bound %.7f, area %.7f, V3 %.7f'%(lower,*geometry(u,v)[:2]))
