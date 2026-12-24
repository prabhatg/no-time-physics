"""Hard four-scalar exchange and on-shell soft external legs, mostly plus."""
import numpy as np
from scipy.optimize import brentq
from vertex import P,s,g,wave,m2,small,out,pi
def tree(L):
    ans=[]
    for b,c,d in [(1,2,3),(2,1,3),(3,1,2)]:
        a=L[0]
        u=P(a-L[b])/2
        v=P(L[c]-L[d])/2
        ans.append(((u@g@v)**2-m2(u)*m2(v)/2)/m2(P(a+L[b])))
    return np.array(ans)
def check(L,m):
    small(sum(L))
    for r in L:small(m2(P(r))+m)
    for r in L:
        for z in L:small(P(r+z)@g@P(r-z))
def wide(u,m):
    p=wave([3*u,0,0],m)
    q=wave([-u,0,0],m)
    t=2*np.arcsin(np.sqrt(4*np.sin((p[0]+q[0])/8)**2-np.sin(u/2)**2-m/4))
    L=np.array([p,q,-wave([u,t,0],m),-wave([u,-t,0],m)])
    check(L,m)
    small(np.sum(s(L),axis=0)[1]+4*np.sin(u)**3)
    return L
def soft(L,m,k):
    # add an outgoing, transverse-to-plane soft ray. All legs incoming.
    K=-wave([0,0,k])
    x=-L[2,1]
    y=brentq(lambda w: 2*wave([x,w,-k/2],m)[0]-L[0,0]-L[1,0]-K[0],0,pi/2,xtol=1e-14)
    R=L.copy()
    R[2:]=[-wave([x,y,-k/2],m),-wave([x,-y,-k/2],m)]
    small(sum(R)+K)
    total=0.
    for i,r in enumerate(R):
        small(m2(P(r))+m)
        H=R.copy()
        H[i]+=K
        # longitudinal test with gauge xi along x, including both permutations
        t=P(2*r+K)/2
        pole=m2(P(r+K))+m
        small(2*P(K)@g@t-pole)
        total+=2*(P(K)@g@t)*t[1]/pole*sum(tree(H))
    return total
for m in [0.,2.]:
    L=wide(pi/6,m)
    R=g@s(L).sum(axis=0)
    amp=tree(L)
    out('m2 t deltaE deltaPx channels total',m,-L[2,2],R[0],R[1],*amp,sum(amp))
    target=sum(amp)*R[1]
    for k in [.01,.0001,1e-6]:
        w=soft(L,m,k)
        out('soft k gauge-contracted external legs and limit',k,w,target)
    assert abs(w-target)<3e-5
for u in [.2,.05,.01,.002]:
    L=wide(u,0.)
    out('u, normalized three hard channels, total',u,*(tree(L)/u**2),sum(tree(L))/u**2)
assert abs(sum(tree(L))/u**2-27/4)<.0002
for m in [0.,2.]:
    u=pi/6
    p=wave([3*u,0,0],m);q=wave([-u,0,0],m)
    A,B=-s(p)[0],-s(q)[0]
    d=(1/A+1/B)/(2*(np.sin(3*u)/A+np.sin(u)/B))
    numer=(s(p)@g@s(q))**2-m2(s(p))*m2(s(q))/2
    expected=d*(np.cos(3*u)-np.cos(u))*numer
    for w in [.05,.005,.0005]:
        def legs(t):
            return [p,q,-wave([3*u-t,w,0],m),-wave([-u+t,-w,0],m)]
        t=brentq(lambda t:sum(legs(t))[0],0,u,xtol=1e-15)
        L=np.array(legs(t))
        check(L,m)
        exact=s(L).sum(axis=0)[1]*sum(tree(L))
        out('forward m2 w delta/w2 hard*defect and limit',m,w,t/w**2,exact,expected)
    assert abs(exact-expected)<2e-5
