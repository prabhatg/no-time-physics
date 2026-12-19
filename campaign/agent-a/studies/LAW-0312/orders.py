"""Exact Eisenstein-integer determinant for every gauge-fixed assignment."""
from itertools import permutations
from math import factorial
from fractions import Fraction as F
from collections import Counter
import numpy as np

def sample(p):
    n=len(p); v=(0,)+p+(n+1,)
    N=n+2
    up=[[] for _ in v];edges=[]
    for i in range(N):
        for j in range(i+1,N):
            if v[i]<v[j] and not any(v[i]<u<v[j] for u in v[i+1:j]):
                up[i].append(j);edges.append((i,j))
    tree={ (i,up[i][0]) for i in range(N-1) }
    chords=sorted(set(edges)-tree); k=len(chords)
    def path(a):
        i=0;w=set()
        while i<N-1:
            j=up[i][a];w.add((i,j));i=j
        return w
    u,l=path(0),path(-1)
    def bridge(edge):
        seen={edge[0]}
        while True:
            m=len(seen)
            for e in edges:
                if e!=edge and any(i in seen for i in e):seen.update(e)
            if m==len(seen):return edge[1] not in seen
    bridges=[e for e in edges if bridge(e)]
    # exponent arrays indexed by ternary digits
    ix=np.arange(3**k,dtype=np.int64)
    zero=ix*0
    phase={e:ix//3**j%3 for j,e in enumerate(chords)}
    rev=sum(((-phase[e])%3)*3**j for j,e in enumerate(chords)) if k else ix
    loop=sum((phase.get(e,zero) for e in u),zero)-sum((phase.get(e,zero) for e in l),zero)
    assert np.all((loop[rev]+loop)%3==0)
    dp={0:(zero+1,zero)}
    for i in range(N):
        nxt={}
        for mask,(a,b) in dp.items():
            for j in range(N):
                if mask>>j&1:continue
                sign=(-1)**((mask>>(j+1)).bit_count())
                e=min(i,j),max(i,j)
                if i==j:x,y=2*a,2*b
                elif e not in edges:continue
                else:
                    s=1 if i>j else -1
                    sign*=s
                    if e not in phase:x,y=a,b
                    else:
                        z=s*phase[e]%3
                        x=np.where(z==0,a,np.where(z==1,-b,b-a))
                        y=np.where(z==0,b,np.where(z==1,a-b,-a))
                t=mask|1<<j
                c,d=nxt.get(t,(zero,zero))
                nxt[t]=c+sign*x,d+sign*y
        dp=nxt
    a,b=dp[(1<<N)-1]
    assert np.all(a[rev]==a-b) and np.all(b[rev]==-b)
    # DP partial sums bounded by 2*8!*2^8. Use unbounded integers for weights.
    w=[(x*x-x*y+y*y)**2 for x,y in zip(a.tolist(),b.tolist())]
    assert min(w)>0
    W=F(sum(t*(2 if j%3==0 else -1) for t,j in zip(w,loop.tolist())),2*sum(w))
    return k,len(w),len(bridges),sum(i>0 and j<N-1 for i,j in bridges),len(u^l),W

for n in range(7):
    rows=[]
    for p in permutations(range(1,n+1)):
        r=sample(p)
        rows.append(r)
        print('order',n,''.join(map(str,p)) or '-',*r)
    assert len(rows)==factorial(n)
    print('summary',n,'ranks',sorted(Counter(r[0] for r in rows).items()),
          'states bridges interior',*[sum(r[i] for r in rows) for i in [1,2,3]],
          'no loop,neg,zero,pos',sum(r[4]==0 for r in rows),
          *[sum(r[4]>0 and (r[5]>0)-(r[5]<0)==z for r in rows) for z in [-1,0,1]],
          'mean',float(sum(r[5] for r in rows)/len(rows)))
