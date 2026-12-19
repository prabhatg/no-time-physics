"""Integer incidence test for nested 4-boxes. Repeated edges cancel."""
from collections import Counter
from itertools import product
from math import sqrt
def boundary(n):
    # A run of n directed edges per line telescopes at its endpoints.
    D=Counter()
    for i in range(4):
        for t in product(range(-n//2,n//2),repeat=3):
            D[i,t,-n//2]+=1
            D[i,t,n//2]-=1
    return D
prev=None
for n in (4,8,16,32):
    b=boundary(n)
    v=sum(x*x for x in b.values())
    assert v==8*n**3 and sum(b.values())==0
    if prev is not None:
        cross=sum(prev[k]*x for k,x in b.items())
        assert cross==0
        print('cov total nested and adjacent increments',cross,-sum(x*x for x in prev.values()))
    print('side edge variance density rms current/marks/mixed(.01 variance)',n,v,sqrt(v)/n**4,n**-2,sqrt(v+.01*n**4)/n**4)
    prev=b
print('mixed equal contribution side',8/.01)
