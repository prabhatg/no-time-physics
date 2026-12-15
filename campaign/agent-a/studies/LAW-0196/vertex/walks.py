"""Full n=1 minimal fourth trace moment per corner in Q[s]/(s²-2)."""
from flint import fmpq_poly as poly, fmpq
from itertools import combinations, permutations, product
from math import factorial
from collections import Counter
s=poly([0,1])
sn=[poly(0),s/2,poly(1),s/2,poly(0),-s/2,poly(-1),-s/2]
total=poly(0)
for k in range(1,5):
    subtotal=poly(0)
    for S in combinations(range(4),k):
        if 2 not in S:continue
        for sigma in product((-1,1),repeat=k):
            sign=dict(zip(S,sigma))
            # x and y displacements before the z step determine its phase.
            steps=Counter(sum(sign[j] for j in path[:path.index(2)] if j<2)
                          for path in permutations(S))
            for a,b in product(steps,repeat=2):
                for phase in (0,2,4,6):
                    delta=sn[(phase+a)%8]-sn[(phase+b)%8]
                    subtotal+=steps[a]*steps[b]*delta**4
    weight=fmpq(3*2**k,162*4*(2**k*factorial(k))**2)
    v=(weight*subtotal)%(s*s-2)
    print('axes',k,v[0],v[1])
    total+=v
print('total',total[0],total[1])
