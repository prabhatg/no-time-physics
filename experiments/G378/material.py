"""Classical marked trajectories for projective, resonant two-qubit collisions."""
from functools import lru_cache
from itertools import product
from math import sin
import numpy as np
from scipy.linalg import expm

# event tuple: departure, arrival, carrier in, site in, carrier out, exchanged,
# site mask before and after. The source pays one motion token per encounter.
def initial_bit(i,pattern):
    return (i+pattern)%2 if pattern<2 else int(i%3!=1)

def cells(width,pattern):
    return sum(initial_bit(i,pattern)<<i for i in range(1,width+1))
def settings():return list(product((3,4),(6,10),(0,1),(.51,.89)))

@lru_cache(None)
def probability(theta):
    h=np.array([[0.,1.],[1.,0.]])
    return abs(expm(-1j*theta*h)[1,0])**2

def benchmark(config,renew=False):
    width,bank,pattern,theta=config;initial=cells(width,pattern)
    def walk(x,d,c,mask,left,events,weight):
        if x==0 or left==0:
            yield events,weight,int(x==0),int(x==0 and left>0);return
        site=(initial if renew else mask)>>x&1
        for swap in (0,1):
            prob=probability(theta) if site!=c else 0.
            w=weight*(prob if swap else 1-prob)
            if not w:continue
            nxt=site if swap else c
            mat=(mask^(1<<x)) if swap and not renew else mask
            nd=-d if x==width or swap else d
            e=(x,x+nd,c,site,nxt,swap,mask,mat)
            if not renew:assert c+mask.bit_count()==nxt+mat.bit_count()
            yield from walk(x+nd,nd,nxt,mat,left-1,events+(e,),w)
    yield from walk(1,1,1,initial,bank,(),1.)

def forecasts(config,renew=False):
    """Breadth-first propagation using explicit cell arrays and closed Rabi law."""
    w,bank,pattern,angle=config
    sites=tuple([0]+[initial_bit(i,pattern) for i in range(1,w+1)])
    active=[((),1,1,1,sites,1.)]
    for k in range(bank):
        new=[]
        for hist,x,d,c,sites_now,mass in active:
            n=sites_now[x]
            chances=(1.,0.) if n==c else (1-sin(angle)**2,sin(angle)**2)
            for s,f in enumerate(chances):
                if f==0:continue
                arr=list(sites_now);nxt=c
                if s:
                    nxt=n
                    if not renew:arr[x]=c
                nd=d if x<w and s==0 else -d
                bits=lambda v:sum(z<<j for j,z in enumerate(v))
                event=(x,x+nd,c,n,nxt,s,bits(sites_now),bits(arr))
                h=hist+(event,);p=mass*f
                if x+nd==0 or k==bank-1:yield h,p,int(x+nd==0),int(x+nd==0 and k+1<bank)
                else:new.append((h,x+nd,nd,nxt,tuple(arr),p))
        active=new
