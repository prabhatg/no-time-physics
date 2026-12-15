"""Witness generator only. All integers are checked independently."""
from fractions import Fraction as Q
from math import factorial as fac, comb
def shifted(M):
    q=Q(20,27)
    B=M//2+1
    h=1/(6*B+256*q)
    v=h*h/(2*(1-h*h/12))
    score=h-6*B*v-256*q*v/(1-9*v)
    return int(score*10**9)

def matrix():
    m=[]
    for i in range(8):
        m.append([Q(1,1+i+j) for j in range(8)]+[-Q(1,9+i)])
    for i in range(8):
        m[i]=[x/m[i][i] for x in m[i]]
        for j in range(8):
            if j!=i:
                m[j]=[u-m[j][i]*v for u,v in zip(m[j],m[i])]
    return [r[-1] for r in m]+[Q(1)]

for M in (16,32):
    print(M,shifted(M))
print(*matrix())
