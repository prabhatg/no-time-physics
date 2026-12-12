import numpy as np
from math import log,exp,sqrt
from register import convert
import json
N=2**23
limit=log(2*4096/.01)
eps=sqrt(4*limit/N)
def rot(t):
    return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
def states(i,rule,sign):
    # The one charged mode is loaned, a neutral record rotates, then it returns.
    eta=.38+.05*i
    nu=.33+.025*i
    beta=(-1)**i*(.15+.047*i)
    w=np.kron(rot(.16*i)[:,0],rot(-.11*i)[:,0])
    def pass_through(src,M):
        # C,S sites in the one-excitation sector.
        loaded=np.kron(rot(np.pi/2),np.eye(4))@np.r_[src,np.zeros(4)]
        loaded[4:]=M@loaded[4:]
        returned=np.kron(rot(-np.pi/2),np.eye(4))@loaded
        assert np.linalg.norm(returned[4:])<1e-10
        return returned[:4]
    m=np.kron(rot(eta),np.eye(2))
    r=pass_through(w,m)
    s=pass_through(r,m if rule=='repeat' else np.kron(np.eye(2),rot(eta)))
    d=np.exp(1j*beta)*pass_through(w,np.kron(rot(eta+sign*nu),np.eye(2)))
    return w,r,s,d
def dark(w,r,s,L):
    a=np.array([1.,-L,1.])
    x=np.sqrt(abs(a)/sum(abs(a)))
    # Explicit Householder combiner. First row equals signed amplitudes.
    v=np.array([1,0,0])-np.sign(a)*x
    H=np.eye(3)-2*np.outer(v,v)/(v@v)
    ports=np.sum(abs(H@(x[:,None]*np.stack((w,r,s))))**2,axis=1)
    assert abs(sum(ports)-1)<1e-10
    return ports
def two(x,y):
    return np.clip([np.linalg.norm(x+t*y)**2/4 for t in [1,-1j]],0,1)
def upper(k):
    if k==0:return 1-exp(-limit/N)
    if k==N:return 1.
    p=k/N
    lo,hi=p,1.
    for _ in range(60):
        u=(lo+hi)/2
        if u>=1:break
        if p*log(p/u)+(1-p)*log((1-p)/(1-u))>limit/N:hi=u
        else:lo=u
    return hi
def lock():
    rng=np.random.default_rng(84003)
    for i in range(12):
        for rule in ['repeat','replace']:
            for sign in (-1,1):
                w,r,s,d=states(i,rule,sign)
                if sign==-1:
                    pilot=rng.binomial(N,two(w,r)[0])
                    L=2*(2*pilot/N-1)
                    hits=rng.binomial(N,dark(w,r,s,L)[0])
                    u=rng.binomial(N,two(r,d))
                    v=rng.binomial(N,two(s,d))
                    losses=rng.negative_binomial(N,[1/16]*2+[.1]*4)
                elif rule=='repeat':
                    v=rng.binomial(N,two(s,d))
                    losses=losses.copy()
                    losses[4:]=rng.negative_binomial(N,[.1,.1])
                def z(a):return complex(*(2*a/N-1))
                yield dict(i=i,rule=rule,sign=sign,pilot=pilot,hits=hits,L=L,u=u,v=v,
                           losses=losses,upper=upper(hits),center=L*z(u)-z(v),
                           radius=(abs(L)+2)*sqrt(upper(hits))+(abs(L)+1)*eps)
if __name__=='__main__':print(json.dumps(list(lock()),default=convert,indent=1))
