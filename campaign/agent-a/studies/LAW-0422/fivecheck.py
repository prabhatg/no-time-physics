"""Five-center spacelike guessing audit. No experimental records."""
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
from math import comb, sqrt
# Radon sides can ignore zero coefficients. Maximize the variance multiplier.
sides=[(a,b) for a in range(1,5) for b in range(a,6-a)]
v,a,b=max((1-F(1,2*i)-F(1,2*j),i,j) for i,j in sides)
assert v==F(7,12)
print('max_multiplier sides min_diameter_sq',v,a,b,1/v)
# Two examples with orthogonal centered regular sets.
# R-square of centered unit-side n-vertex regular simplex is (n-1)/(2n).
for tri,seg in [(F(12,7),F(12,7)),(F(1),F(8,3))]:
    cross=tri/3+seg/4
    assert cross==1
    d2=[tri]*3+[seg]+[cross]*6
    print('tri_sq seg_sq cross_sq late_pairs_at_1.2',tri,seg,cross,sum(t>F(6,5)**2 for t in d2))
# Equatorial bits and local bits are timely. Apex-to-apex is late.
bits=list(product(range(2),repeat=5))
def grade(x):
    misses=(x[3]!=x[4])*2
    return (F(20-misses,20),int(not misses))
def score(xs):
    return tuple(sum(col,F())/len(xs) for col in zip(*(grade(x) for x in xs)))
assert score(bits)==(F(19,20),F(1,2))
print('mean_directed perfect',*score(bits))
even=[x for x in bits if sum(x)%2==0]
for k in range(1,5):
    for J in combinations(range(5),k):
        counts=Counter(tuple(x[j] for j in J) for x in even)
        assert len(counts)==2**k and set(counts.values())=={2**(4-k)}
assert all(sum(x[:3]+(x[j],))%2==x[7-j] for x in even for j in (3,4))
print('parity_strings uniform_up_to recovered_perfect',len(even),4,1)
# One-sided preregistration template, no observed shots.
def tail(p,n=24,k=17):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
for p in (F(1,2),F(51,100),F(4,5)):
    print('p and tail17of24',p,'%.10f'%float(tail(p)))
# Illustrative trusted lower distance, upper timing and lab extent bounds
reach=F(299792458*410,10**9)+4
assert reach**2<F(12,7)*100**2
print('reach_m threshold_m margin_m','%.6f %.6f %.6f'%(float(reach),100*sqrt(12/7),100*sqrt(12/7)-float(reach)))
