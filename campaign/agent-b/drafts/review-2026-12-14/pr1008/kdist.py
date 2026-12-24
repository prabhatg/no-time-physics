# B: empty-count law of LAW-0475 from B's own rebuild of the LAW-0473 source (exact)
import sys; sys.path.insert(0,'.')
from w473 import W, lam_of
from fractions import Fraction as F
from itertools import product
for N in (2,3,4):
    lam=lam_of(N,F(1,4)); dist={}; uni={}
    for X in product(product((0,1),repeat=3),repeat=N):
        allu=all(len(set(x))==1 for x in X)
        for w,p in W(N,lam,X).items():
            k=sum(f==0 for f in w)
            dist[k]=dist.get(k,0)+p/8**N
            if allu: uni[k]=uni.get(k,0)+p/2**N   # condition on each slot 000 or 111 (2^N words)
    # A's generating function coefficients
    from math import comb
    G={k:lam*F(comb(N,k),2**N)+(1-lam)*({0:F(3,4),1:F(1,4)}.get(k,0)) for k in range(N+1)}
    print("N",N,"lambda",lam,"K dist",[str(dist.get(k,0)) for k in range(N+1)],"matches G:",all(dist.get(k,0)==G[k] for k in range(N+1)))
    print("   given every slot 000 or 111:",{k:str(v) for k,v in sorted(uni.items())})
# variance of K/N: exact, and the two-branch coin-toss reading
for N in (10,100,1000,10**6):
    lam=lam_of(N,F(1,4)); n=F(N)
    m=lam*n/2+(1-lam)/4; m2=lam*(n/4+n*n/4)+(1-lam)/4
    print("N",N,"Var(K/N)",float((m2-m*m)/n**2))
print("coin toss between K/N=1/2 and 0 with prob 1/2 each: variance",F(1,2)*F(1,4)-F(1,4)**2)
