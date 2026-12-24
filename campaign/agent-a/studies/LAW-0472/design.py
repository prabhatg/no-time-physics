"""Verify the finite witness decomposition and plan a prospective test."""
from math import sqrt,log,ceil
from scipy.stats import binom
from causal import *
from audit import read,rotate,patterns
def calc(u,a,k):
    i=(k+1)%3
    j=3-k-i
    e=[tuple(int(t==l) for t in range(3)) for l in range(3)]
    sign=(-1)**(u[i]+u[j])
    d=8*int(a==i+1)*(int(u==e[k])+int(u==tuple(1-t for t in e[k]))-int(u==e[i])-int(u==e[j]))
    t=4*int(a==i+1)*sign
    r=8*int(u in (e[i],e[j]))
    return d-t,t,r
for u,a in product(U,range(4)):
    score=8*int(sum(u)==1 and label(u)==a)
    for k in range(3):
        h,t,r=calc(u,a,k)
        flip=tuple(v^int(j==k) for j,v in enumerate(u))
        assert h==-calc(flip,a,k)[0] and abs(h)<=4 and abs(t)<=4
        assert score<=h+t+r
print('96 pointwise inequalities and signs checked')
K=4*(sqrt(2*log(4))+2*sqrt(2*log(3)))
print('finite coefficient %.9f ceiling at score .70 %d'%(K,int((10*K)**2)))
print('first impossible N at .70',int((10*K)**2)+1)
# Verify full three-column cancellation directly on the two-slot candidate.
h,W,Q=read('term0')
W,Q=rotate(W,Q)
B=W.reshape(2,2,2,2,2,2,4,4).astype(float)
for i in range(3):B-=B.mean(axis=(i,i+3),keepdims=True)
assert abs(B).max()<1e-10
print('simultaneous column contrast maximum %.1f'%abs(B).max())
# Single predesignated slot per independently reset pair. Keep every eligible trial.
p=2/3
q=.70
n=4000
k=int(binom.isf(.001,n,p))+1
print('wins eligible',k,n,'size %.9g power %.9g'%(binom.sf(k-1,n,p),binom.sf(k-1,n,q)))
print('at hypothetical 2800: point BF %.8g'%np.exp(2800*log(q/p)+1200*log((1-q)/(1-p))))
print('power at 1 percent lost %.8g'%binom.sf(k-1,n,q*.99))
print('resets in expectation %.5f'% (n*8/3))
print('minimum joint efficiency %.9g'% (p/q))
# Uniform prior over Bernoulli null success rates in [0,2/3], alternative
# [2/3,1]. Use all Bernoulli sequences for the prospective 2800 example.
from scipy.special import betainc,betaincc
print('at hypothetical 2800: interval BF %.8g'%(2*betaincc(2801,1201,p)/betainc(2801,1201,p)))
