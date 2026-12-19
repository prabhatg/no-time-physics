from itertools import permutations
from collections import Counter
import numpy as np
def adj(p):
    x=np.array(p)
    return np.triu(x[:,None]<x,1).astype(int)
def hist(c):
    return tuple(np.bincount((c@c)[c>0],minlength=len(c)))
def paths(c):
    v=np.ones(len(c),int);r=[]
    for _ in range(len(c)-1):
        v=c@v
        r.append(int(v.sum()))
    return tuple(r)
def search():
    for n in range(3,9):
        d={}
        for p in permutations(range(n)):
            c=adj(p);s=hist(c)
            q=d.setdefault(s,p)
            if paths(adj(q))!=paths(c):
                return q,p
if __name__=='__main__':
    for p in search():
        c=adj(p);print(p,hist(c),paths(c));print(c)
