# B rebuild of the LAW-0473 source (from pr1004/check.py, without its test block)
# Agent B independent check of LAW-0473 finite construction (exact rationals)
from fractions import Fraction as F
from itertools import product
import random
S=range(3)  # sites A,B,C = 0,1,2 ; flag value 0 = none, i+1 = site i
def wstar(x):
    if x[0]==x[1]==x[2]: return {0:F(1)}
    maj=[i for i in S if sum(x[j]==x[i] for j in S)>=2]
    return {m+1:F(1,2) for m in maj}
def listener(i,x):
    j,k=[t for t in S if t!=i]
    return {i+1:F(1)} if x[j]!=x[k] else {0:F(1)}
def W(N,lam,X):
    """X: tuple of N slot settings (each a 3-tuple). returns dict flagword->prob"""
    out={}
    for i in S:
        d={():F(1)}
        for s in range(N):
            nd={}
            for w,p in d.items():
                for f,q in listener(i,X[s]).items(): nd[w+(f,)]=nd.get(w+(f,),0)+p*q
            d=nd
        for w,p in d.items(): out[w]=out.get(w,0)+lam*p/3
    for s0 in range(N):
        d={():F(1)}
        for s in range(N):
            dist=wstar(X[s]) if s==s0 else {f:F(1,3) for f in (1,2,3)}
            nd={}
            for w,p in d.items():
                for f,q in dist.items(): nd[w+(f,)]=nd.get(w+(f,),0)+p*q
            d=nd
        for w,p in d.items(): out[w]=out.get(w,0)+(1-lam)*p/N
    return out
def lam_of(N,e): return (4*N*e-1)/F(2*N-1)
def score(N,lam):
    # one retained slot 0, fair inputs, conditional on mixed word; other slots' settings fair too
    win=F(0);tot=F(0);empty=F(0)
    for X in product(product((0,1),repeat=3),repeat=N):
        W_=W(N,lam,X); pX=F(1,8**N)
        mixed=len(set(X[0]))>1
        for w,p in W_.items():
            if w[0]==0: empty+=pX*p
            if mixed:
                tot+=pX*p
                x=X[0]
                if w[0] and sum(x[j]==x[w[0]-1] for j in S)>=2: win+=pX*p
    return win/tot, empty
def consistent(N,lam,samples):
    # deterministic local strategies: site i maps its incoming bits (len N) -> outgoing bits (len N)
    pats=list(product((0,1),repeat=N))
    W_={X:W(N,lam,X) for X in product(product((0,1),repeat=3),repeat=N)}
    flagwords=list(product(range(4),repeat=N))
    bad=0
    strategies=product(*[list(product(pats,repeat=len(pats)))]*3) if samples is None else \
        ( tuple(tuple(random.choice(pats) for _ in pats) for _ in S) for _ in range(samples))
    n=0
    for st in strategies:
        n+=1;tot=F(0)
        for w in flagwords:
            inc=[tuple(int(w[s]==i+1) for s in range(N)) for i in S]
            outs=[st[i][pats.index(inc[i])] for i in S]
            X=tuple(tuple(outs[i][s] for i in S) for s in range(N))
            tot+=W_[X].get(w,0)
        if tot!=1: bad+=1
    return n,bad
