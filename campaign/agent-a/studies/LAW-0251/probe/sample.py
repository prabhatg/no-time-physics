"""Unconditional signed records. Rows encode counts of output -1, blank and +1."""
from itertools import product
import numpy as np
rng=np.random.default_rng(251)
print("route open axis sign key minus blank plus")
for r,o in product(range(3),range(2)):
    e=o*[.90,.84,.81][r]
    v=.96*np.exp(-.08*r)
    p=e+(1-e)*.0001
    probs=[]
    labels=list(product(range(3),[-1,1],range(4)))
    for a,b,k in labels:
        sign=b*(1 if k in (0,a+1) else -1)
        m=e*v*sign
        probs.extend([(p-m)/2,1-p,(p+m)/2])
    rows=rng.multinomial(5_000_000,np.array(probs)/24).reshape(-1,3)
    for label,row in zip(labels,rows):
        print(r,o,*label,*row)
