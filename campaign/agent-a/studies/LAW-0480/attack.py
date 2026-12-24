"""Construct a factorized quantum rival. No target data or external packages."""
from fractions import Fraction as F
from itertools import combinations
from math import cos, pi, log


def subsets(items):
    return (s for k in range(len(items)+1) for s in combinations(items,k))


def check(N, r):
    arms=tuple(range(N))
    p=(1+(N-2)*r)/(N-1)
    # Real unequal positive amplitudes. G denotes the all-spectator Gram matrix.
    x=[F(2*i+1, 3*N) for i in arms]
    G=lambda i,k: F(1) if i==k else r
    for j in arms:
        other=[i for i in arms if i!=j]
        norm2=sum(G(i,k) for i in other for k in other)
        for i in other:
            assert sum(G(i,k) for k in other)**2/norm2==p
    # Both endpoint layers contribute sqrt(p), other layers contribute r.
    def intensity(S):
        return sum(x[i]**2 for i in S) + sum(2*x[i]*x[k]*p*r**(len(S)-2)
                                               for i,k in combinations(S,2))
    for T in subsets(arms):
        if len(T)<2:
            continue
        num=sum((-1)**(len(T)-len(S))*intensity(S) for S in subsets(T))
        den=sum(2*p*x[i]*x[k] for i,k in combinations(T,2))
        assert num/den==(r-1)**(len(T)-2)
    return p

for N in range(3,9):
    for r in [F(0),F(1,3),F(998,1000),F(1)]:
        check(N,r)
print('exact Gram and subset checks passed, N=3..8 at r=0,1/3,0.998,1')
theta=2*pi/137.035999177
r=cos(theta)**2
print('theta %.10f r %.10f Gaussian variance per arm at three %.10f'%(theta,r,-log(r)))
for N in (3,4,5,8):
    p=(1+(N-2)*r)/(N-1)
    print('N=%d optimal isolated-pair factor %.10f minimum geometric-mean deficit %.10f'%(N,p,1-p))
for q in (1,2,8,17,34,68):
    print('q=%d triple fringe binary %.9f Gaussian %.9f'%(q,cos(q*theta)**2,r**(q*q)))
