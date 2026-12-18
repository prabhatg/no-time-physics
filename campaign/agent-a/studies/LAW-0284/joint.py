"""Signed contraction on two compact D4 boxes. All graph sums use integers."""
from collections import Counter, defaultdict
from itertools import permutations, combinations, product
from functools import cache
from math import prod, factorial, perm
from fractions import Fraction as F
import numpy as np
import sys
ax=[1<<i for i in range(4)]
even=[i for i in range(16) if not i.bit_count()%2]
odd=sorted(set(range(16))-set(even))
def oid(i):return ax.index(i if i in ax else 15-i)+4*(i not in ax)
def bits(j):return np.array([j>>i&1 for i in range(4)],dtype=int)
def geometry(m):
    X=np.eye(4,dtype=int)
    for c in range(3*m):
        if c<m:
            y=even[c];b=2*bits(y)
            rr=[(oid(y^a)%m,2*s*X[i]) for i,a in enumerate(ax) for s in (-1,1)]
        else:
            b=1+2*bits(c-m)
            rr=[(oid(i)%m,2*bits(i^(c-m))-1) for i in odd]
        assert len(set(i for i,r in rr))==m if c>=m else len(set(i for i,r in rr))==4
        for i,r in rr:yield c,i,b,r
I=np.eye(4,dtype=int)
x,y,z,t=I
P=lambda a:np.outer(a,a)
S=lambda a,b:np.outer(a,b)+np.outer(b,a)
v=x-y
tests=[(t,S(x,y)),(t,P(x)-P(y)),(x+y,S(v,z)),(x+y,P(v)-2*P(z)),(t,P(t)),(t,S(x,t)),(t,P(x)),(t,P(x)+P(t)),(x+y,P(x)+S(x,y)),(x-y,S(x+y,z)),(x-y,P(x+y)-2*P(z))]
modes=[(2,2),(2,3),(0,2),(1,2),(2,0),(2,1),(0,1),(1,0)]
hist=defaultdict(lambda:np.zeros((8,4),object))
def read(path):
    global small
    for line in open(path):
        n,code,masks,*w=line.split()
        vec=np.array(list(map(int,w)),object).reshape(8,4)
        if n=='4':
            small=vec
            continue
        m=Counter(int(a,16) for a in masks)
        for h in [0,1]:
            allow=[a for a in m if a.bit_count()%2==h]
            for l in range(len(allow)+1):
                for subset in combinations(allow,l):
                    q=720*16**l//prod(factorial(m[a]-(a in subset)) for a in m)
                    hist[int(code),h,sum(1<<a for a in subset)]+=vec*q
    for (code,h,s),vec in hist.items():
        if not s:
            for u in range(8):assert sum(vec[u])<0
    print('histogram entries',len(hist))
@cache
def contract(code,h,blocked,H):
    v=np.zeros((8,4),object)
    for (c,p,s),w in hist.items():
        if c==code and h==p and not s&blocked:
            v+=w*perm(16-H,6-s.bit_count())
    assert not (v%720).any()
    return v//720
def direct_table():
    scale,_,keys,legend,*rows=open('direct/wide-pairs.txt').read().splitlines()
    assert F(scale.split()[1])==F(64,4126865529514466304)
    keys=[tuple(map(int,k.split('/'))) for k in keys.split()]
    legend=list(map(int,legend.split()[1:]))
    return {(a,b):legend[ord(rows[i][j])-65] for i,a in enumerate(keys) for j,b in enumerate(keys)}
def solve(n,file):
    G={4:68319313920,8:4126865529514466304}[n]
    norm=G//64
    E=list(geometry(n))
    def red(b):
        k=tuple(map(int,b%4))
        return min(k,tuple(map(int,(b+2)%4))) if n==4 else k
    idx={(red(b),tuple(r)):i for i,(c,a,b,r) in enumerate(E)}
    assert len(idx)==len(E)==24*n
    def action(p,s,u):
        return [idx[red(b[p]*s+u),tuple(r[p]*s)] for c,a,b,r in E]
    # generate signed permutations and translations by elementary generators
    gens=[action(list(p),np.ones(4,int),0) for p in [(1,0,2,3),(1,2,3,0)]]
    gens+=[action(list(range(4)),np.array([-1,1,1,1]),0)]
    gens+=[action(list(range(4)),np.ones(4,int),2*bits(a)) for a in even[:n]]
    rays=defaultdict(list)
    for i,(c,a,b,r) in enumerate(E):rays[c,a%4].append(i)
    chords=defaultdict(list)
    for c in range(3*n):
        for i,j in permutations(range(4),2):
            for a,d in product(rays[c,i],rays[c,j]):
                chords[E[a][1],E[d][1],tuple(E[d][3]-E[a][3])].append((c,a,d))
    assert len(chords)==24*n and {len(v) for v in chords.values()}=={6}
    direct=direct_table()
    @cache
    def choices(i,j):
        p=[i,j]+sorted(set(range(4))-{i,j})
        out=Counter()
        for (a,b,_),pairs in chords.items():
            if (a%4,b%4)!=(i,j):continue
            for (C,cx,cy),(D,dx,dy) in combinations(pairs,2):
                for z,w,r,l in product(*(rays[u,k] for u in [C,D] for k in p[2:])):
                    start=[a,b,E[z][1],E[w][1]]
                    rev=sum((v//4)<<j for j,v in enumerate(start))
                    code=rev^(E[r][1]//4*4+E[l][1]//4*8)
                    out[C,D,cx,cy,dx,dy,code,rev]+=1
        assert sum(out.values())==2*n*15*16
        return out
    @cache
    def intmask(i,j,c):
        p=[i,j]+sorted(set(range(4))-{i,j})
        return sum((E[rays[c,k][0]][1]//4)<<l for l,k in enumerate(p))
    def pair(e,f):
        s,u,_,_=E[e]
        t,v,_,_=E[f]
        i,j=u%4,v%4
        if i==j:return 0,0
        if n==8:d=direct[(s,u),(t,v)]
        else:d=norm*(F(41728,81) if s==t else F(274432,891))
        tot=0
        for (C,D,cx,cy,dx,dy,z,rev),mult in choices(i,j).items():
            if s==t and s in (C,D):continue
            a=0 if s==C else 1 if s==D else 2
            b=0 if t==C else 1 if t==D else 2 if a!=2 or s==t else 3
            mode=modes.index((a,b))
            occ={s,t,C,D}
            if n==8:
                blocked=sum(1<<(intmask(i,j,r)^rev) for r in occ if r<n)
                H=sum(r>=n for r in occ)
                assert blocked.bit_count()+H==len(occ)
                vec=contract(z^(u//4)^(2*(v//4)),rev.bit_count()%2,blocked,H)[mode]
            else:
                vec=small[mode]
                mult*=perm(12-len(occ),2)*128
            same=(e in (cx,dx))+2*(f in (cy,dy))
            tot+=mult*sum(w*[4,6,9][(g&same).bit_count()] for g,w in enumerate(vec))
        assert tot%4==0 and int(d)==d
        return int(d),tot//4
    B=np.zeros((len(E),len(E)),object)
    seen=set()
    tally=Counter()
    for a,b in combinations(range(len(E)),2):
        if (a,b) in seen:continue
        orbit=set()
        rem=[(a,b)]
        while rem:
            i,j=rem.pop()
            if (i,j) in orbit:continue
            orbit.add((i,j))
            rem+=[(j,i)]+[(g[i],g[j]) for g in gens]
        d,c=pair(a,b)
        assert pair(b,a)==(d,c)
        for i,j in orbit:
            B[i,j]=d+c
            if n==8:assert direct[E[i][:2],E[j][:2]]==d
        seen|=orbit
        tally[d,c]+=len(orbit)
    assert len(seen)==len(E)*(len(E)-1)
    print('n',n,'norm',norm,'ordered off-diagonal, direct / crossed / sum')
    for (d,c),count in sorted(tally.items()):
        print(count,F(d,norm),F(c,norm),F(d+c,norm),round(float(F(d+c,norm)),6))
    assert all((w>0)==(E[i][1]%4!=E[j][1]%4) for (i,j),w in np.ndenumerate(B))
    legend=sorted(set(B.flat))
    print(n,norm,*legend,file=file)
    for row in B:print(''.join(chr(65+legend.index(q)) for q in row),file=file)
    return B,norm,E,action
if __name__=='__main__':
    read(sys.argv[1])
    with open(sys.argv[2],'w') as out:
        for n in [4,8]:solve(n,out)
