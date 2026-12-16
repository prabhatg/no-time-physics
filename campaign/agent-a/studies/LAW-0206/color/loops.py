"""Z3 center Wilson transport on the same causal covers."""
from itertools import product
from fractions import Fraction as F
import numpy as np
from scipy.sparse import csr_matrix
from collections import Counter
from csv import DictReader
from sprinkle import paired
from common import intervals
def mean(k,closed=False):
    # Enumerate ALL 2k links, h_i in additive Z3, no independent-face assumption.
    den=x=y=0
    for edges in product(range(3),repeat=2*k):
        h=[(a+b)%3 for a,b in zip(edges[::2],edges[1::2])]
        weight=30**(sum(a==b for a,b in zip(h,h[1:]))+int(closed and h[0]==h[-1]))
        den+=weight
        x+=weight*(3*int(h[0]==h[1])-1)
        y+=weight*(3*int(h[0]==h[-1])-1)
    return F(x,2*den),F(y,2*den)
w=F(29,32)
for k in [2,3,4]:
    assert mean(k)==(w,w**(k-1))
    print('chain',k,'W1, Wlast',*mean(k))
c=mean(3,True)
assert c[0]==c[1]!=w*w and w-w*w>F(1,100)
print('closed triangle W1, Wlast',*c)
# Same original histories and tube comparison
old={}
for line in open('vortex.log'):
    f=line.split()
    if f[0].isdigit():
        n,r,N,*z=map(int,f)
        old[n,r]=N,z[3:7],z[-1]
def inside(x,y):
    a,d=float(x).as_integer_ratio()
    return abs(a)*100<y*d
tally=Counter()
print('n r N paths1plus faces1 glued2 maxK read2 tubeN11 tubeN21 tubeN12 tubeN22')
for row in DictReader(open('panel.csv')):
    if row['d']!='4' or row['mode']!='poisson':continue
    n,r=int(row['n']),int(row['r'])
    P,R,g,perm=paired(4,n,r)
    N=len(P)
    assert N==int(row['N'])==old[n,r][0]
    assert [sum(g==j) for j in range(6)]==[int(row['h'+j]) for j in 'ASMCEH']
    # Check original x tags
    t,x,y,z=np.rint(P[g==4]*10**7).astype('int64').T
    for tag,name in [(7400000,'inner'),(9800000,'outer')]:
        assert sum((t-10**7)**2>(x-tag)**2+y*y+z*z)==int(row[name])
    tubes=[0]*4
    for t,x,y,z in P:
        if not inside(y,24) or not inside(z,24):continue
        a,d=float(t).as_integer_ratio()
        for j in range(4):
            if abs(a-d)*100 < (24 if j<2 else 48)*d and inside(x,12 if j%2==0 else 24):
                tubes[j]+=1
    assert tubes==old[n,r][1]
    # Link independence check: terminal links are all distinct, even between sinks.
    L=R & (intervals(R)==0)
    source=0
    assert not R[:,source].any()
    counts=L[source].astype('int64')@L
    mids=perm[L[source,perm]]
    faces=two=0
    for end in np.flatnonzero(counts):
        paths=mids[L[mids,end]]
        k=len(paths)
        assert k==counts[end] and len(set(map(int,paths)))==k
        assert not L[source,end] and not R[end,source]
        faces+=max(k-1,0)
        two+=max(k-2,0)
    assert sum(counts)==sum(int(L[i].sum()) for i in mids)
    ok=int(two>0 and w-w*w>F(1,100))
    print(n,r,N,int(sum(counts)),faces,two,int(counts.max()),ok,*tubes)
    tally[(n,bool(r))]+=np.array([1,int(faces>0),ok,faces,two,old[n,r][2]])
print('summary n heldout N read1 read2 faces1 glued2 earlier_tube_hits')
for key,val in sorted(tally.items()):
    print('summary',key[0],int(key[1]),*val)
assert sum(v[0] for v in tally.values())==132
