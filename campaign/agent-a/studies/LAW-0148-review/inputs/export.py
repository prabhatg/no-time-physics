"""The common input is the archived choice of coordinates and splitting."""
from ambient import Model, basis, compute, Span, char, add
from fractions import Fraction
from collections import Counter
from math import lcm
M=Model((0,1,1,1))
E,_=compute(M,True)
def lift(v):
    o={}
    for k,c in v.items():add(o,M.transfer(k,True),c)
    return o
A=[lift(v) for k,v in E[1].items() if not char(k)]
S=Span()
for k in basis(True)[1]:
    if not char(k):S.push(M.transfer(k),{k:-1})
def row(k,c):
    i,j,m,x,*ab=k
    return (i,j,m,*x,*(ab or [0,0]),c.numerator,c.denominator)
def emit(v):
    print(len(v),file=f)
    for k,c in sorted(v.items()):print(*row(k,c),file=f)
D=1
with open('basis.txt' if __name__=='__main__' else 'alt.txt','w') as f:
    print(len(A),len(S.piv),file=f)
    for v in A:emit(v)
    for k,(v,pre) in sorted(S.piv.items()):
        z=lift(pre)
        assert min(v)==k and v[k]==1
        emit(v);emit(z)
        D=lcm(D,*(c.denominator for c in list(v.values())+list(z.values())))
print('denominators',D,Counter(c.denominator for v in A for c in v.values()))
