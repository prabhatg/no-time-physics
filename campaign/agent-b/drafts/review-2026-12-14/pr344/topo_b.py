"""Agent B: Chern data of the revised bicubic monad 0->V->O(1,0)^3+O(0,1)^3->O(1,1)+O(2,2)->0 on X=(3,3) in P2xP2."""
from fractions import Fraction as F
from itertools import product
def I(a,b):  # integral over X of J1^a J2^b, a+b=3, via ambient (3J1+3J2)
    return (3 if (a-1,b)==(2,2) or False else 0)
def intX(poly):  # poly: dict (a,b)->coef with a+b=3
    tot=0
    for (a,b),c in poly.items():
        # int_A J1^a J2^b (3J1+3J2) : nonzero iff exponents reach (2,2)
        tot+=c*(3*(a+1==2 and b==2)+3*(a==2 and b+1==2))
    return tot
def pw(l,n):  # (x J1 + y J2)^n as dict
    from math import comb
    x,y=l; return {(k,n-k):comb(n,k)*x**k*y**(n-k) for k in range(n+1)}
B=[(1,0)]*3+[(0,1)]*3; C=[(1,1),(2,2)]
def ch(n):
    d={}
    for s,ls in ((1,B),(-1,C)):
        for l in ls:
            for k,v in pw(l,n).items(): d[k]=d.get(k,0)+s*v
    return d
c1=[sum(l[i] for l in B)-sum(l[i] for l in C) for i in (0,1)]
ch2=ch(2); ch3=ch(3)
c2={k:-F(v,2) for k,v in ch2.items()}          # c1=0: c2=-ch2
c2J=[intX({(a+1,b):v for (a,b),v in c2.items()}),intX({(a,b+1):v for (a,b),v in c2.items()})]
c2TX=[36,36]
ind=intX({k:F(v,6) for k,v in ch3.items()})      # index = ch3 for c1=0 on CY
print('c1(V) =',c1)
print('c2(V).J =',c2J,' c2(TX)-c2(V) =',[a-b for a,b in zip(c2TX,c2J)])
print('index(V) =',ind,' c3(V) =',2*ind,' downstairs (/9):',F(ind,9))
print('h0(C) on X = 9+36 =',9+36,' h0(B)=18, h1(V)=27 if H0(V)=0')
