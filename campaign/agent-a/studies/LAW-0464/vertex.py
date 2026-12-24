"""Cubic Wilson product in physical offset phases. Momenta are covectors."""
import numpy as np
from itertools import permutations
from math import pi
a=np.array([.5,1,1,1])
g=np.diag([-1.,1.,1.,1.])
def P(p):return 2*np.sin(p*a/2)/a
def C(p):return np.cos(p*a/2)
def s(p):return np.sin(p*a)/a
def m2(v):return v@g@v
def wave(v,m=0):return np.r_[-4*np.arcsin(np.sqrt(4*np.sum(np.sin(np.array(v)/2)**2)+m)/4),v]
def tt(p,phase=0):
    n=P(p)[1:]
    n=n/np.linalg.norm(n)
    u=np.cross(n,np.eye(3)[np.argmin(abs(n))])
    u/=np.linalg.norm(u)
    v=np.cross(n,u)
    x=np.outer(u,u)-np.outer(v,v)
    y=np.outer(u,v)+np.outer(v,u)
    return np.pad((np.cos(phase)*x+np.sin(phase)*y)/np.sqrt(2),((1,0),(1,0)))
def gauge(p,x):
    u=g@P(p)
    return np.outer(u,x)+np.outer(x,u)
def V(p,q,k):
    def part(x,y,z):return np.einsum('ab,a,c->abc',g,C(z),P(x-y))
    return part(p,q,k)+part(q,k,p).transpose(2,0,1)+part(k,p,q).transpose(1,2,0)
def current(p,q,A,B):
    v=V(p,q,-p-q)
    return g@np.einsum('abc,def,ad,be->cf',v,v,A,B,optimize=True)@g/4
def action(ps,hs):return np.sum(current(*ps[:2],*hs[:2])*(g@hs[2]@g))
def out(*args):print(*(f'{x:.10g}' if isinstance(x,(float,np.floating)) else x for x in args))
def small(x,tol=1e-11):assert np.max(abs(x))<tol,np.max(abs(x))
if __name__=='__main__':
    rng=np.random.default_rng(464)
    for i in range(300):
        p,q=map(wave,rng.uniform(-pi,pi,(2,3)))
        if i%2:q[0]*=-1
        k=-p-q
        A,B=tt(p,rng.uniform(0,6)),tt(q,rng.uniform(0,6))
        Y=rng.normal(size=(4,4))
        H=Y+Y.T
        U=V(p,q,k)
        W=g*C(k)*(m2(P(q))-m2(P(p)))-np.outer(P(p),P(k)*C(p))+np.outer(P(k)*C(q),P(q))
        small(U@(g@P(k))-W)
        T=current(p,q,A,B)
        small(P(k)@T)
        small(T-T.T)
        e=action([p,q,k],[A,B,H])
        for order in permutations(range(3)):
            small(action([np.array([p,q,k])[j] for j in order],
                         [np.array([A,B,H])[j] for j in order])-e)
        l=i%4
        d=np.eye(4)[l]*2*pi/a[l]
        F=np.eye(4);F[l,l]=-1
        small(current(p+d,q,F@A@F,B)-F@T@F)
        t=current(p,-p,A,A)
        r=g@s(p)
        small(t-np.outer(r,r))
        small(current(p,p*np.array([1,-1,-1,-1]),A,A)[0])
        assert np.linalg.norm(r[1:])<r[0]+1e-12
    out('300 TT pairs. vector Ward, tensor Ward, 6 permutations, offsets and integrated charges below 1e-11')
    for z in [pi,pi/2,pi/4,.2]:
        k=wave([0,0,z])
        p=-k/2
        X=gauge(p,np.eye(4)[1])
        H=np.diag([0,1.,-1.,0])
        t=action([p,p,k],[X,X,H])
        small(t+.5*m2(P(p))**2)
        # K(X)=0 even when p itself is off the radiative mass shell
        u=g@P(p);b=X@P(p);tr=np.trace(g@X)
        small(m2(u)*X-np.outer(u,b)-np.outer(b,u)+np.outer(u,u)*tr+g*(P(p)@b-m2(u)*tr))
        out('z/pi P2 two-gauge amplitude',z/pi,m2(P(p)),t)
    # Two opposite signs of temporal frequency, x momenta of pi/2 each
    p=wave([pi/2,0,0])
    q=p.copy();q[0]*=-1
    T=current(p,q,tt(p),tt(q))
    small(P(p+q)@T)
    out('alternating pair: density, x pressure, site symbol, incidence symbol',T[0,0],round(T[1,1],9)+0.,0.,P(p+q)[1])
    p=wave([pi/3,0,0]);q=wave([2*pi/3,0,0])
    T=current(p,q,tt(p),tt(q))
    small(P(p+q)@T)
    out('traveling alternating pair: P0, density, flux, x pressure',P(p+q)[0],T[0,0],T[0,1],T[1,1])
