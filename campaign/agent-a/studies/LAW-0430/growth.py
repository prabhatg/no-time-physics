"""Rooted shell doubling. Exact generating polynomial evaluated with upward rounding."""
from decimal import Decimal as D, localcontext, ROUND_CEILING
from math import log2
# N_0=1. Conditional on N_R, N_2R/N_R is a mean of copies of N_R.
# Evaluate E[(K/(K+1))**N_R]. Markov prefactor <= e < 3.
def failure(p,R,K):
    with localcontext() as c:
        c.prec=200
        c.rounding=ROUND_CEILING
        p=D(p)
        x=D(K)/(K+1)
        for _ in range(R): x=(1-p)*x+p*x*x
        return min(D(1),3*x)
for R in (128,256,512,1024):
    for p in ('0.05','0.1','0.25','0.5'):
        # Select largest power of 2 justified by tail <= .01
        low=0;high=1025
        while high-low>1:
            d=(low+high)//2
            if failure(p,R,(R+1)*(1<<d))>D('.01'):high=d
            else:low=d
        print('R',R,'p',p,'99pct D strictly above',low,'Pr[D<=4] upper %.6e'%float(failure(p,R,(R+1)*16)))
assert failure('.05',512,513*16)<D('.01')
# Independent trajectory count, never materialize the tree. Integer populations.
import numpy as np
rng=np.random.default_rng(43011)
for p in (.05,.1,.25,.5):
    N=np.ones(20000,dtype=np.int64);B=N.copy()
    for k in range(1,97):
        N+=rng.binomial(N,p)
        B+=N
        assert N.min()>0 and B.min()>0 and B.max()<2**61
        if k==48: A=B.copy()
    d=np.log2(B/A)
    print('R 48 p',p,'mean D %.6f SE %.6f <=4 %d/20000'%(d.mean(),d.std(ddof=1)/np.sqrt(d.size),(d<=4).sum()))
# Exact lattice L1-ball control, 2,3,4 spatial dimensions
from math import comb
def count(d,R):
    return sum(2**k*comb(d,k)*comb(R,k) for k in range(d+1))
for d in (2,3,4):
    for R in (48,512):
        print('grid d',d,'R',R,'D %.7f'%log2(count(d,2*R)/count(d,R)))
# A closed causal diamond from the root to any one descendant is a chain.
for R in (48,512):
    print('path R',R,'D %.7f'%log2((2*R+1)/(R+1)))
