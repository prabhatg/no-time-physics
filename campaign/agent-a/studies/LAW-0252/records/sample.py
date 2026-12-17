"""Selected key marginal. The other independent unused keys integrate out."""
from itertools import product
import numpy as np
rng=np.random.default_rng(252)
print('speedIndex route axis sign key minus blank plus')
for s in (1,2,3):
    probs=[]
    labels=list(product(range(8),range(3),(-1,1),range(4)))
    for i,a,b,k in labels:
        p=.94-.004*i-.004*(s-1)
        length=(.01,.02,.03,.05,.06,.07,.08,.09)[i]
        v=.99*np.exp(-.12-(s-1)*length)
        c=b*(1 if k in (0,a+1) else -1)*p*v
        probs.extend([(p-c)/2,1-p,(p+c)/2])
    rows=rng.multinomial(80_000_000,np.array(probs)/len(labels)).reshape(-1,3)
    for label,row in zip(labels,rows):
        print(s,*label,*row)
