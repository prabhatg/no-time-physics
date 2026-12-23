"""Two sampling rules for the SAME four-port graph. Integer comparisons, independent pairs."""
from math import sqrt,pi,gamma,log2
import numpy as np
from scipy.stats import binom
rng=np.random.default_rng(43217)
N=160000
def diamond(d):
    # x=sum d_i t_i. 9*||x||^2=12 sum d_i^2 -3 (sum d_i)^2.
    s=d.sum(axis=1)
    return (s>=0)&(3*(d*d).sum(1)<=s*s)
def draw(r):
    return rng.integers(0,r+1,(N,4),dtype=np.int64)
def eligible(r):
    out=[];n=0
    while n<N:
        x=draw(r)
        z=x[diamond(x)&diamond(r-x)]
        out.append(z);n+=len(z)
    return np.vstack(out)[:N]
def ci(v):
    p=v.mean();z=1.959963985
    a=p+z*z/(2*N);b=z*sqrt(p*(1-p)/N+z*z/(4*N*N))
    return p,(a-b)/(1+z*z/N),(a+b)/(1+z*z/N)
def frac(d):return gamma(d+1)*gamma(d/2)/(2*gamma(1.5*d))
for d in (3,4,5):print('spacetime dimension',d,'comparable %.9f'%frac(d))
for r in (4,16,64,256,1024):
    x,y=draw(r),draw(r)
    prod=(x<=y).all(1)|(x>=y).all(1)
    target=2*((r+2)/(2*r+2))**4-1/(r+1)**4
    assert abs(prod.mean()-target)<.005
    a,b=eligible(r),eligible(r)
    v=diamond(a-b)|diamond(b-a)
    print('r',r,'original %.7f [%.7f %.7f]'%ci(prod),'exact %.7f'%target,'restricted %.7f [%.7f %.7f]'%ci(v))
# Exhaustive continuum-subcone site counts at small sizes via layer sums in four integer dimensions.
from itertools import product
for r in (1,2,4,8):
    g=np.array(list(product(range(r+1),repeat=4)))
    a=g[diamond(g)&diamond(r-g)]
    s=sum(int(diamond(a-b).sum()) for b in a)
    print('r',r,'round sites',len(a),'exact comparable %.8f'%((2*s-len(a))/len(a)**2))
for r in (32,128,512,1024):
    def ball(j):return (10*j**3+15*j**2+11*j+3)//3
    print('spatial R',r,'D %.8f'%log2(ball(2*r)/ball(r)))
k=int(binom.isf(.01,2500,.1))+1
print('pairs 2500 threshold',k,'size %.8f power %.8f'%(binom.sf(k-1,2500,.1),binom.sf(k-1,2500,.125)))
# Added after the last of five pointwise intervals narrowly missed .1.
# Preserve it above. Independent fixed-size follow-up with a separate seed.
rng=np.random.default_rng(432199)
r=1024
s=0
for _ in range(5):
    d=eligible(r)-eligible(r)
    s+=(diamond(d)|diamond(-d)).sum()
N*=5
print('follow-up',N,'hits',s,'restricted %.8f [%.8f %.8f]'%ci(np.arange(N)<s))
