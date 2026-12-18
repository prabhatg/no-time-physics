"""Exact Cauchy-Binet exterior products. Each Haar pair has denominator 2."""
from collections import Counter
from functools import cache
from itertools import product
from fractions import Fraction as F

@cache
def swap(u,v):
    # number of inversions when appending v to u, modulo two
    inv=0
    while v:
        inv^=(u>>(v&-v).bit_length()).bit_count()&1
        v&=v-1
    return inv

# Bits 0..7 and 8..15 are the two old-column replicas per lift.
# 16..17 and 18..19 are local center rows in the respective replicas.
def ordinary(i):
    m=3<<(2*i)
    for a in (0,1):
        yield ((m<<(8*a))|(3<<(16+2*a))),2
    for b,c in product(range(2),repeat=2):
        yield (257<<(2*i+b)) | (5<<(16+c)),1

def joined(i,j):
    # Two linear entries of a common Haar matrix.
    for a,b,u,v in product(range(2),repeat=4):
        x,y=(u,v) if a!=b else (1-u,1-v)
        p=(1<<(16+2*a+u))|(1<<(8*a+2*i+v))
        q=(1<<(16+2*b+x))|(1<<(8*b+2*j+y))
        # Same-replica antisymmetric epsilon factors and the order of its two entries.
        flip=0 if a!=b else (u^v^(u>x)^(i>j))
        yield p|q,(-1)**flip

@cache
def local(edges,pairs):
    ans={0:1}
    for choices in [ordinary(e) for e in edges]+[joined(*p) for p in pairs]:
        nxt=Counter()
        for x,w in choices:
            for y,v in ans.items():
                if x&y:continue
                sign=swap(x&255,y&255)^swap((x>>8)&255,(y>>8)&255)^swap((x>>16)&3,(y>>16)&3)^swap(x>>18,y>>18)
                nxt[x|y]+=w*v*(-1)**sign
        ans=nxt
    out=Counter()
    for m,v in ans.items():
        if (m>>16)&3 == m>>18:out[m&65535]+=v
    return {k:w for k,w in out.items() if w}

VV='V'; RR='D'; SS='S'; TT='T'; XX='X'; EE='E'
P=(0,1); Q=(2,3)
# D has chord Q and fills P, E has chord P and fills Q.
spec={VV:((0,1,2,3),()),RR:(P,()),EE:(Q,()),SS:(Q,(P,)),TT:(P,(Q,)),XX:((),(P,Q))}
@cache
def center(kind):
    e,p=spec[kind]
    out=Counter()
    for colors in product(range(2),repeat=len(e)+(1 if p else 0)):
        L,R=[local(tuple(v for i,v in enumerate(e) if colors[i]==h),p if p and colors[-1]==h else ()) for h in range(2)]
        for a,u in L.items():
            for b,v in R.items():out[a|(b<<16)]+=u*v
    return {k:w for k,w in out.items() if w}

# Each center's #old entries per lift is even, with equal replica weights;
# keep the four 8-bit column masks separate for inversion signs.
def sgn(x,y):
    return (-1)**(swap(x&255,y&255)^swap((x>>8)&255,(y>>8)&255)^swap((x>>16)&255,(y>>16)&255)^swap(x>>24,y>>24))
@cache
def wedge(kinds):
    if not kinds:return {0:1}
    if len(kinds)==1:return center(kinds)
    A=wedge(kinds[:-1]);B=center(kinds[-1])
    C=Counter()
    for u,x in A.items():
        for v,y in B.items():
            if not u&v:C[u|v]+=x*y*sgn(u,v)
    return {k:w for k,w in C.items() if w}

def complete(l,r):
    assert sum(len(spec[e][0])+len(spec[e][1]) for e in l+r)==16
    A=wedge(l);B=wedge(r)
    z=sum(x*B.get(~u&0xffffffff,0)*sgn(u,~u&0xffffffff) for u,x in A.items())
    return F(z,1<<16)

if __name__=='__main__':
    for k in spec:print('center masks',k,len(center(k)))
    for l,r in [('VV','VV'),('VV','VDE'),('VV','SSD'),('VV','STX'),('VV','VXX'),('VS','STT')]:
        print(l,r,complete(l,r),len(wedge(l)),len(wedge(r)),flush=True)
