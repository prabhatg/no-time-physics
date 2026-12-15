from collections import defaultdict
from itertools import combinations_with_replacement as choose
from math import cos,pi
from fractions import Fraction as F
D=defaultdict(list)
for g in range(3,9):
    S=list(choose(range(-2,3),g))
    for r in [0,1]:
        if (120-(15+r)*g)%3 or (15+r)*g>120:continue
        h=(120-(15+r)*g)//3
        for A in S:
            if r==0 and (sum(A) or sum(x**3 for x in A)):continue
            for B in S:
                if sum(A)+3*sum(B):continue
                rows=[(1+6*b,-4-6*b,2-6*b,-3+6*a,6-6*a,-6*r*a) for a,b in zip(A,B)]
                def tr(k):return sum(m*y**k for row in rows for m,y in zip((6,3,3,2,1,1),row))
                assert tr(1)==tr(3)==0 and all(2*q+u+d==0 for q,u,d,*_ in rows)
                D[tr(2)].append((g,r,h,A,B,F(43-8*g,6)))
C=[(k,v) for k,v in sorted(D.items()) if len(set(x[0] for x in v))>1]
print('charge sum collision bins across generations',len(C))
if C:
    k,v=C[0]
    for g in sorted(set(x[0] for x in v)):
        print('witness',k,*min(x for x in v if x[0]==g))
for row in [(-2,0,2,0),(-2,1,1,1)]:
    p=pi/12
    T=0
    for a in row[:3]:
        v=(1,-4,2,-3+6*a,6-6*a,-6*a*row[3])
        T+=sum(2*m*(1-cos(p*y)) for m,y in zip([6,3,3,2,1,1],v))
    print('π/12',row,'%.9f'%T)
