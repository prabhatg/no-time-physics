from shared import get,covers
from geometry import geometry
import numpy as np
from collections import Counter
def gate(x,y):return x*y>0 and 162*y*y<=100*x*x<=242*y*y
def trace(mask,M,h,lab):
    # Maximum number of vertices, minimum label of endpoint, same rule recursively.
    path={}
    for i in sorted(mask):
        prev=[j for j in path if M[j,i]]
        best=max(prev,key=lambda j:(len(path[j]),-lab[j]),default=None)
        path[i]=(path[best] if prev else [])+[i]
    if not path:return 0,0
    chain=path[max(path,key=lambda j:(len(path[j]),-lab[j]))]
    assert all(x in mask for x in chain)
    return len(chain),1+sum(int(h[v]-h[u]) for u,v in zip(chain,chain[1:]))
scores=Counter();hist=Counter();delays=set()
for d in [2,4]:
    for n in [128,256,512,1024]:
        _,R=get(d,n,0);C=covers(R)
        h=np.zeros(n,dtype=int)
        for i in range(n):
            h[i]=1+h[C[:,i]].max(initial=0)
        D=h[None,:]-h[:,None]
        assert D[C].min()>=1 and D[R].max()<=60
        labels=np.random.default_rng([201,d,n]).permutation(n)
        hist.update(map(int,D[C]))
        masks=geometry(d,n)
        print(d,n,'covers',int(C.sum()),'range',int(D[C].max()))
        for split in [0,1]:
            bins=[{i for i in mask if not split or labels[i]%2==b} for mask,b in zip(masks,[0,1,1,0])]
            if split:
                assert not (bins[0]&bins[-1]) and not ((bins[1]|bins[2])&(bins[0]|bins[-1]))
            for name,M in [('transitive',R),('cover',C)]:
                z=[trace(m,M,h,labels) for m in bins]
                print('  ',split,name,*z)
                for col in [0,1]:
                    xs=[p[col] for p in z]
                    for rev in [0,1]:
                        A,B,E=xs[0],xs[rev+1],xs[-1]
                        for j,b in enumerate([gate(A,B),gate(B,E),gate(A,B) and gate(B,E),min(A,B,E)>=2]):
                            scores[split,name,col,rev,j]+=b
print('hist',*sorted(hist.items()))
print('total',sum(hist.values()),max(hist))
for split in [0,1]:
 for name in ['transitive','cover']:
    for col in [0,1]:
        for rev in [0,1]:
            print(split,name,['vertices','tagged'][col],rev,*[scores[split,name,col,rev,j] for j in range(4)])
