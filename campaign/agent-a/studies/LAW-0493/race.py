"""No timing input. Two branches consume local contacts from a common router.
Only visible branch labels of outputs are recorded. Exact dyadic preparation and races.
"""
from collections import defaultdict
from itertools import product
from functools import lru_cache
from fractions import Fraction as Q
from math import exp,log,lgamma,fsum
@lru_cache(None)
def local(state):
    if state=='E': return ((1,'F',Q(1,2)),(0,'P',Q(1,2)))
    if state in ('F','P'): return ((int(state=='P'),'E',1),)
    word,i=state
    return ((word[i],(word,(i+1)%len(word)),1),)
@lru_cache(None)
def step(a,b,p):
    out=defaultdict(Q)
    for i,(s,u) in enumerate(((a,p),(b,1-p))):
        for y,t,v in local(s):
            j,k=(a,t) if i else (t,b)
            if y: out[i,j,k]+=u*v
            else:
                for key,w in step(j,k,p).items(): out[key]+=u*v*w
    assert sum(out.values())==1
    return out
def dist(m,n,p=Q(1,2)):
    states=['E'] if m==0 else [(tuple(y for z in w for y in (1-z,z)),0) for w in product(range(2),repeat=m)]
    cur={(0,a,b):Q(1,len(states)**2) for a in states for b in states}
    Y=[]
    for i in range(n):
        d=defaultdict(Q)
        for (u,a,b),v in cur.items():
            for (y,j,k),w in step(a,b,p).items(): d[u*2+y,j,k]+=w*v
        Y.append([Q(0)]*(2**(i+1)))
        for (u,a,b),v in d.items(): Y[-1][u]+=v
        assert sum(Y[-1])==1
        cur=d
    return Y
def binom(N,p):
    return [exp(lgamma(N+1)-lgamma(k+1)-lgamma(N-k+1)+k*log(p)+(N-k)*log(1-p)) for k in range(N+1)]
def plan(N,p,q):
    f=binom(N,q)
    i=N; a=0.
    while i>0 and a+f[i]<=.0125:
        a+=f[i]; i-=1
    return i+1,a,fsum(binom(N,p)[i+1:])
if __name__=='__main__':
    fresh=dist(0,8)
    rep=dist(2,8)
    for k,(v,w) in enumerate(zip(fresh,rep),1):
        print('n',k,'TV',sum(abs(a-b) for a,b in zip(v,w))/2)
        assert v==v[::-1] and w==w[::-1]
        if v!=w:
            j=max(range(2**k),key=lambda i:v[i]-w[i])
            print('max positive string',bin(j)[2:].zfill(k),'fresh',v[j],'repeat',w[j])
    cut=[i for i,(a,b) in enumerate(zip(fresh[-1],rep[-1])) if a>b]
    def prob(v): return sum(v[i] for i in cut)
    p,q=prob(fresh[-1]),prob(rep[-1])
    print('8-label test A=0 B=1. Count these strings as positive')
    print(' '.join(bin(i)[2:].zfill(8) for i in cut))
    print('probabilities',p,q,float(p),float(q))
    for N in [500,1000,2000,5000,10000,20000]:
        c,a,b=plan(N,float(p),float(q))
        print('N %d cutoff %d type I %.7g power %.7g'%(N,c,a,b))
    for m in (0,2):
        for f in (Q(51,100),Q(55,100)):
            print('router',f,'m',m,'prob %.9g'%float(prob(dist(m,8,f)[-1])))
    print('period three sensitivity %.9g'%float(prob(dist(3,8)[-1])))
    # Independent fair label flips after capture. No deletion or reordering.
    for err in (.01,.05):
        for v in fresh[-1],rep[-1]:
            print('read flip %.2f retained probability %.9g'%(err,fsum(float(a)*err**((i^j).bit_count())*(1-err)**(8-(i^j).bit_count()) for j,a in enumerate(v) for i in cut)))
