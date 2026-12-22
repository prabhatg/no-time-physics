"""Five settings in a single round. Exact classical side information controls."""
from itertools import product,combinations
from collections import defaultdict
from math import comb
from fractions import Fraction as F
from scipy.optimize import brentq
X=list(product((0,1),repeat=5))
def sign(x):return (-1)**sum(x)
def law(h):return {x:(1+h*sign(x))/32 for x in X}
def perfect(p):
    # Two candidate apexes are indices 3 and 4. Infer missing bit via majority parity.
    return max(sum(p[x] for x in X if sign(x)==k) for k in [-1,1])
def tail(q):return sum(comb(24,j)*q**j*(1-q)**(24-j) for j in range(17,25))
for h in [F(0),F(1,50),F(-1,25),F(1,2),F(1)]:
    p=law(h)
    for n in range(1,5):
        for subset in combinations(range(5),n):
            sub=defaultdict(F)
            for x in X:sub[tuple(x[i] for i in subset)]+=p[x]
            assert all(v==F(1,2**n) for v in sub.values())
    q=perfect(p)
    assert q==(1+abs(h))/2
    print('h optimal_perfect tail',h,q,'%.10g'%float(tail(q)))
# Pre-shared hidden 1-bit label completely defeats even the full uniformity check.
a,b=law(F(-1)),law(F(1))
assert all((a[x]+b[x])/2==F(1,32) for x in X)
assert (perfect(a)+perfect(b))/2==1
print('observed full law uniform, with side bit perfect 1')
limit=brentq(lambda q:tail(q)-.05,.5,.6)
print('size .05 q and |h|, no budget for other failures','%.10g'%limit,'%.10g'%(2*limit-1))
# Error budget when audit failure spoils a whole campaign.
print('upper with .01 global audit failure and q=.51','%.10g'%(.01+tail(.51)))
