from collections import defaultdict
import numpy as np
from math import log
from scipy.special import ive
r=np.random.default_rng(3116601)
def check(n,j):
    v=np.r_[0,r.permutation(n)+1,n+1]
    edges={};up=[[] for _ in v]
    for i in range(n+1):
        s=v[i+1:]
        m=np.minimum.accumulate(np.where(s>v[i],s,n+3))
        for d in np.flatnonzero(s==m):
            k=int(d)+i+1
            edges[i,k]=len(edges)
            up[i].append(k)
    # The first successor is the next prefix maximum, the last is the next suffix minimum.
    def route(a):
        i=0;w=0
        while i<n+1:
            k=up[i][a];w^=1<<edges[i,k];i=k
        return w
    w=route(0)^route(-1)
    faces=[];strict=[]
    for i in range(n+1):
        middles=defaultdict(list)
        for a in up[i]:
            for b in up[a]:middles[b].append(a)
        for b,ls in middles.items():
            if len(ls)<2:continue
            tight=False
            if len(ls)==2:
                mid=v[i+1:b]
                tight=np.count_nonzero((mid>v[i])&(mid<v[b]))==2
            def arm(a):return (1<<edges[i,a])|(1<<edges[a,b])
            # over F2, star basis spans all pairs of arms
            base=arm(ls[0])
            for a in ls[1:]:
                c=base^arm(a)
                faces.append(c)
                if tight:strict.append(c)
    def resolve(cols):
        piv={};touched=0
        for x in cols:
            touched|=x
            while x:
                k=x.bit_length()-1
                if k not in piv:
                    piv[k]=x;break
                x^=piv[k]
        y=w
        while y and y.bit_length()-1 in piv:y^=piv[y.bit_length()-1]
        if y:
            # Explicit link sign flip orthogonal to every column yet odd on query
            u=1<<(y.bit_length()-1)
            for k in sorted(piv):
                if (u&piv[k]).bit_count()%2:u|=1<<k
            assert (u&w).bit_count()%2 and all((x&u).bit_count()%2==0 for x in cols)
        return [len(piv),int(bool(w&~touched)),int(bool(y))]
    return [len(edges),int(len(edges)>3*len(v)-6),w.bit_count(),*resolve(strict),*resolve(faces)]
for n in [64,128,256,512,1024]:
    beta=3*n/(5*log(n))
    data=[]
    for j in range(64):
        row=check(n,j)
        print('order',n,j,*row)
        data.append(row)
    print('summary',n,format(beta,'.9g'),*np.sum(data,axis=0),flush=True)
