"""Generate natural histories by adding one maximal event with an ideal as past."""
from collections import defaultdict, Counter
from itertools import combinations
from functools import lru_cache
from math import comb
lab=(0,0,3,2,1)
triple=(0,0,1)
@lru_cache(None)
def children(P):
    out=[]
    for s in range(1<<len(P)):
        if all(not (s>>j&1) or not (p&~s) for j,p in enumerate(P)):
            out.append(P+(s,))
    return tuple(out)
@lru_cache(None)
def marks(P):
    L=I=0
    for j,s in enumerate(P):
        mask=s
        for i in range(j):
            if s>>i&1:mask&=~P[i]
        L+=mask.bit_count()
        I+=j-s.bit_count()
    return L,I
def swap(P,j):
    if P[j+1]>>j&1:return P
    q=[v^(3<<j) if (v>>j^v>>(j+1))&1 else v for v in P]
    q[j:j+2]=q[j:j+2][::-1]
    return tuple(q)
def twolabs(P):
    edges=[(i,j) for i,j in combinations(range(len(P)),2) if P[j]>>i&1]
    return any(len(set(e+f))==4 and not any(P[max(i,j)]>>min(i,j)&1 for i in e for j in f)
               for e,f in combinations(edges,2))
def induced(P,idx):
    return tuple(sum(1<<j for j,x in enumerate(idx) if P[y]>>x&1) for y in idx)
hist=[[()]];canon=[];multiplicity=[]
for n in range(7):
    if n:hist.append([u for r in hist[-1] for u in children(r)])
    key={}
    for root in sorted(hist[n]):
        if root in key:continue
        queue=[root];key[root]=root
        while queue:
            v=queue.pop()
            assert marks(v)==marks(root)
            for j in range(n-1):
                w=swap(v,j)
                if w not in key:key[w]=root;queue.append(w)
    assert len(key)==len(hist[n])
    canon.append(key);multiplicity.append(Counter(key.values()))
for n,classes in enumerate(multiplicity):
    assert len(classes)==[1,1,2,5,16,63,318][n]
@lru_cache(None)
def poly(P):
    # Polynomial (1+z)^L(1-z)^I, z=i for plane, unit circle for Fourier.
    l,r=marks(P)
    return tuple(sum(comb(l,j)*comb(r,k-j)*(-1)**(k-j)
                   for j in range(max(0,k-r),min(l,k)+1)) for k in range(l+r+1))
def vec(P,kind,N):
    l,r=marks(P);f=poly(P);scale=1<<(N-l-r)
    if kind=='circle':return [x*scale for x in f]+[0]*(N-l-r)
    if kind=='plane':
        return [scale*sum(f[j]*(-1)**(j//2) for j in range(i,len(f),2)) for i in range(2)]
    if kind=='real':return [0]*l+[(-1)**j*comb(r,j) for j in range(r+1)]+[0]*(N-l-r)
    raise ValueError(kind)
