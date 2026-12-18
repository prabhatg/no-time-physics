"""All placements on the eight-old-site quotient, independent crossing-free evaluator."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations, product, permutations
from functools import cache
from math import factorial as fac,prod,comb,perm
from pathlib import Path
import sys
import numpy as np

# Lift the representative color-pair tables by all column permutations and complements.
W={}
saturated={}
for line in Path('old.log').read_text().splitlines():
    key,*vals=line.split()
    if len(key) not in (7,8):continue
    base=tuple(int(u,16) for u in key)
    for p in permutations(range(4)):
        z0=[sum((1<<b)*((m>>a)&1) for a,b in enumerate(p)) for m in base]
        for g in range(16):
            z=tuple(sorted(u^g for u in z0))
            if len(key)==8:
                assert saturated.setdefault(z,int(vals[-1]))==int(vals[-1])
                continue
            dest=[0]*3
            for j,k in enumerate(map(int,vals[-3:]),1):dest[(p[0]^p[j])-1]=k
            dest=tuple(dest)
            if z in W:assert W[z]==dest
            W[z]=dest
assert len(W)==9232
ax=[1,2,4,8]
even=[i for i in range(16) if i.bit_count()%2==0]
odd=[i for i in range(16) if i.bit_count()%2==1]
def unpack(y):return ax.index(y if y in ax else 15^y)+4*(y not in ax)
def bits(y):return np.array([y>>i&1 for i in range(4)],int)
I=np.eye(4,dtype=int)
X,Y,Z,T=I
def geometry():
    for j,c in enumerate(even):
        for u,a in zip(I,ax):
            for sign in (-1,1):yield j,unpack(c^a),2*bits(c),sign*2*u
    for j,c in enumerate(range(16)):
        for y in odd:yield j+8,unpack(y),1+2*bits(c),2*bits(y^c)-1
edges=list(geometry())
inc=Counter((r,i) for r,i,c,b in edges)
active={sum((1<<(v%4)) for v in range(8) if v>=4 and inc[r,v]):r for r in range(8)}
assert len(active)==8
for r,i,c,b in edges:assert inc[r,i]==(2 if r<8 else 1)

# For each hole tuple, hold the integer centers fixed and leave the half rows unassigned.
book=defaultdict(lambda:defaultdict(lambda:[0,0,0]))
for z,ws in W.items():
    h=tuple(j+4*(sum(a>>j&1 for a in z)==3) for j in range(4))
    m=Counter(z)
    tagged=[a for a in m if a in active]
    for q in range(1<<len(tagged)):
        pick=[a for j,a in enumerate(tagged) if q>>j&1]
        ints=sum(1<<active[a] for a in pick)
        den=prod(fac(t-(a in pick)) for a,t in m.items())
        # postpone the falling factorial P(16−excluded,7−|pick|)
        factor=(fac(7)//den)*16**len(pick)
        out=book[h][ints]
        for i,v in enumerate(ws):out[i]+=factor*v
assert len(book)==16

@cache
def available(holes,forbidden,half):
    rows=[0]*3
    for ints,w in book[holes].items():
        if ints&forbidden:continue
        k=perm(16-half,7-ints.bit_count())
        for j,v in enumerate(w):rows[j]+=k*v
    assert all(v%fac(7)==0 for v in rows)
    return tuple(v//fac(7) for v in rows)
@cache
def three(r,s,t):
    forbidden=set((r,s,t))
    return sum(1<<v for v in forbidden if v<8),sum(1 for v in forbidden if v>=8)
# Integer numerators multiply direct weights by four.
@cache
def kernel(i,j,s,t):
    if i%4==j%4:return 0
    k=(i^j)%4-1
    total=0
    for h in book:
        if i not in h or j not in h:continue
        a,b=sorted(set(h)-{i,j})
        for r in range(24):
            facets=4*inc[r,a]*inc[r,b]
            if not facets:continue
            W=available(h,*three(r,s,t))
            w=sum(W)
            if r==s==t:num=9*w
            elif s==t:num=4*w+5*W[k]
            elif r in (s,t):num=6*w
            else:num=4*w+2*W[k]
            total+=facets*num
    return total
def endpoint(q):
    v=np.zeros((2,len(edges)),object)
    for i,(r,a,c,b) in enumerate(edges):
        for end in (c,c+b):
            k=int(q@end)%4
            v[k%2,i]+=int(1-2*(k//2))
    return v

assert len(saturated)==1450
G=0
for z,w in saturated.items():
    m=Counter(z)
    eligible=sorted(set(m)&set(active))
    for n in range(len(eligible)+1):
        for pick in combinations(eligible,n):
            den=prod(fac(v-(a in pick)) for a,v in m.items())
            num=16**n*perm(16,8-n)
            assert num%den==0
            G+=w*(num//den)
assert G==4126865529514466304
print("G8",G)
D=np.array([[kernel(i,j,s,t) for t,j,d,l in edges] for s,i,c,b in edges],object)
assert np.array_equal(D,D.T)
assert all((u==0)==(edges[i][1]%4==edges[j][1]%4) for (i,j),u in np.ndenumerate(D))
coeff=F(256,G*4)
print('n=8 entries',D.shape,'distinct')
for u,w in sorted(Counter(D.flat).items()):print(u,w,u*coeff)
with open(sys.argv[1] if len(sys.argv)>1 else 'wide-pairs.txt','w') as f:
    print('scale',coeff,file=f)
    hist={}
    for (s,i,c,b),(t,j,d,l) in product(edges,repeat=2):
        hist[s,i,t,j]=kernel(i,j,s,t)
    print('table on lexicographic (center,old) keys',file=f)
    ids=sorted(inc)
    print(' '.join(f'{a}/{b}' for a,b in ids),file=f)
    values=sorted(set(hist.values()))
    print('legend',*values,file=f)
    for s,i in ids:
        print(''.join(chr(65+values.index(hist[s,i,t,j])) for t,j in ids),file=f)

P=lambda a:np.outer(a,a)
S=lambda a,b:np.outer(a,b)+np.outer(b,a)
tests=[(T,S(X,Y)),(T,P(X)-P(Y)),(X+Y,S(X-Y,Z)),(X+Y,P(X-Y)-2*P(Z)),(T,P(T)),(T,S(X,T)),(T,P(X)),(T,P(X)+P(T)),(X+Y,P(X)+S(X,Y)),(X-Y,S(X+Y,Z)),(X-Y,P(X+Y)-2*P(Z))]
def project(q,h):
    v=endpoint(q)*np.array([int(b@h@b) for r,a,c,b in edges],object)
    return sum(t@D@t for t in v)*coeff/(8*64*int((h*h).sum()))
res=[]
for i,(q,h) in enumerate(tests):
    u=project(T*0,h)
    v=project(q,h)
    res.append((u,v))
    print('mode',i+1,u,v,'%.8g %.8g'%(float(u),float(v)))
assert res[2:4]==res[-2:]
