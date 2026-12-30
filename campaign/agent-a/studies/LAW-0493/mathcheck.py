"""Exact stationary binary contact checks, standard library only."""
from fractions import Fraction as F
from itertools import product
from math import cos, pi, log2, ceil


def words(n):
    return [''.join(bits) for bits in product('01',repeat=n)]


def probability(w):
    # Random initial phase, then independent pairs of opposite bits.
    ans=F()
    for offset in (0,1):
        if all(w[j]!=w[j+1] for j in range(offset,len(w)-1,2)):
            ans+=F(1,2**(1+(len(w)+offset+1)//2))
    return ans


def solve(M,b):
    a=[row[:]+[q] for row,q in zip(M,b)]
    n=len(a)
    for i in range(n):
        k=next(j for j in range(i,n) if a[j][i])
        a[i],a[k]=a[k],a[i]
        a[i]=[x/a[i][i] for x in a[i]]
        for j in range(n):
            if i!=j:
                a[j]=[x-a[j][i]*y for x,y in zip(a[j],a[i])]
    return [row[-1] for row in a]


def markov(m):
    states=[w for w in words(m) if probability(w)]
    n=len(states)
    mass=[probability(w) for w in states]
    assert sum(mass)==1
    T=[[F()]*n for i in states]
    for i,w in enumerate(states):
        for b in '01':
            p=probability(w+b)/mass[i]
            if p:
                T[i][states.index(w[1:]+b)]=p
        assert sum(T[i])==1
    assert [sum(p*t for p,t in zip(mass,v)) for v in zip(*T)]==mass
    for w in words(m+1):
        p=mass[states.index(w[:-1])]*T[states.index(w[:-1])][states.index(w[1:])] if w[:-1] in states and w[1:] in states else 0
        assert p==probability(w)
    # Mean of y=2*emission-1, conditional on source.
    y=[2*int(w[-1])-1 for w in states]
    b=[sum(t*k for t,k in zip(row,y)) for row in T]
    assert sum(p*d for p,d in zip(mass,b))==0
    M=[[int(i==j)-T[i][j]+mass[j] for j in range(n)] for i in range(n)]
    h=solve(M,b)
    assert all(sum(t*(k+r-q) for t,k,r in zip(row,y,h))==0 for q,row in zip(h,T))
    diff=sum(mass[i]*T[i][j]*(y[j]+h[j]-h[i])**2 for i in range(n) for j in range(n))
    assert diff>0
    cycle='0'+'01'*((m+2)//2)
    run=cycle*3
    assert all(probability(run[i:i+m+1])>0 for i in range(len(cycle)))
    assert cycle.count('1')-cycle.count('0')==-1
    print('m %d states %d matched words %d odd cycle %s variance/contact of output count %s'%
          (m,n,2**(m+1),cycle,diff/4))


for L in range(1,6):
    v=[1]*(L+1)
    for _ in range(20):
        v=[a+b for a,b in zip(v[1:]+[0],[0]+v[:-1])]
    if L==2: assert sum(v)==3*2**10
    print('span %d paths at 20 %d entropy ceiling %.9f'%(L,sum(v),log2(2*cos(pi/(L+2)))))
for m in range(1,8):
    markov(m)
w='001010'
a=probability(w+'1')/probability(w)
b=probability(w[1:]+'1')/probability(w[1:])
assert (probability(w),a,b)==(F(1,32),1,F(3,4))
assert b**16<F(1,80)<b**15
print('anchor',probability(w),'continuation exact',a,'surrogate',b,'all 16 %.9f'%float(b**16))
print('16 anchors mean fresh resets',16/probability(w))
