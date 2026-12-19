from itertools import permutations,combinations
from fractions import Fraction
from math import comb
from collections import defaultdict, Counter
from induce import records

def shape(p):
    n=len(p)
    H=[0]*(n-1)
    edges=[]
    for j in range(n):
        for i in range(j):
            if p[i]<p[j]:
                t=sum(p[i]<p[k]<p[j] for k in range(i+1,j))
                H[t]+=1
                if t==0:edges.append((i,j))
    return tuple(H),edges

def trees(n,edges):
    total=0
    for E in combinations(edges,n-1):
        a={0}
        for _ in range(n):
            for i,j in E:
                if i in a or j in a:a.update([i,j])
        total+=len(a)==n
    return total

# An undirected cover is disconnected iff a prefix is entirely above its suffix.
if __name__=='__main__':
    for n in [4,6,8]:
        d=defaultdict(dict)
        num=Counter()
        for p in permutations(range(n)):
            if any(min(p[:i])==n-i for i in range(1,n)):continue
            H,E=shape(p)
            k,x,e,c,T,*_=records(p)
            assert c==1 and e==H[0]
            d[H].setdefault(T,p)
            num[H,T]+=1
        print('n connected classes split',n,sum(num.values()),len(d),sum(len(z)>1 for z in d.values()))
        ratio,H=max((Fraction(max(z),min(z)),H) for H,z in d.items())
        print('maximum T ratio',ratio,'H',H)
        for T in sorted(d[H]):
            p=d[H][T]
            assert trees(n,shape(p)[1])==T
            print('p',''.join(map(str,p)),'T',T,'multiplicity',num[H,T])
    assert ratio>1
