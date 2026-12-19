"""Exact classification of rational multiples of oscillator frequencies."""
from collections import Counter
from math import isqrt
from fractions import Fraction as Q
from sympy import symbols, Poly, factor_list
from junction import cover, bits, W, I, V
from flint import fmpz_mat
z=symbols('z')
def char(L,B,tw):
    n,edges,_,arms=cover(L,B)
    A=fmpz_mat(2*n,2*n)
    for u in (0,1):A[u,u]=1
    for i,j in edges:
        i=int(i);j=int(j)
        k=next(a for a,p in enumerate(arms) if i in p) if j==n-1 and tw else 0
        for u in (0,1):
            A[2*i+u,2*i+u]+=1;A[2*j+u,2*j+u]+=1
            for v in (0,1):
                A[2*i+u,2*j+v]-=[I,W,V][k][u][v]
                A[2*j+u,2*i+v]-=[I,W,V][-k][u][v]
    f=A.charpoly()
    P=Poly.from_list([int(t) for t in reversed(f.coeffs())],gens=z)
    q,factors=factor_list(P)
    assert q==1 and all(e%2==0 and F.LC()==1 for F,e in factors)
    return Counter({tuple(map(int,F.all_coeffs())):e//2 for F,e in factors})
def compatible(a,b):
    if len(a)!=len(b):return False
    assert a[1]<0 and b[1]<0
    q=Q(b[1],a[1])
    return (isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator
        and all(x*q**k==y for k,(x,y) in enumerate(zip(a,b))))
def net(L,t):
    out=Counter()
    for b in bits:
        f=char(L,b,t)
        assert sum((len(a)-1)*j for a,j in f.items())==6*L+8
        for a,j in f.items():out[a]+=j*(1 if sum(b)%2 else -1)
    return out
def report(label,F):
    pairs=sorted(a for a in F if F[a])
    split=[]
    for a in pairs:
        match=next((v for v in split if compatible(v[0],a)),None)
        if match is None:split.append([a])
        else:match.append(a)
    g=[(sum(F[a] for a in v),v) for v in split]
    print(label,'degrees vs signed multiplicity',[(len(v[0])-1,s) for s,v in g])
    print('all classes with factors',g)
    assert sum((len(a)-1)*r for a,r in F.items())==0
    return any(s for s,v in g)
assert not report('commensurate control',{(1,-1):1,(1,-4):-1})
for L in [0,1,2,4]:
    a=net(L,0);b=net(L,3);diff=a.copy();diff.subtract(b)
    for name,F in [('flat',a),('twist',b),('flat/twist',diff)]:
        assert report((L,name),F)
