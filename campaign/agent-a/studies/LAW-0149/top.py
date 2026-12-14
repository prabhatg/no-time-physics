from ambient import *
from math import lcm
M=Model((0,1,1,1))
S=Span()
for k in basis(True)[2]:
    if not char(k): S.push(M.transfer(k),{k:-1})
def row(k,c):
    i,j,m,x,*ab=k
    c=Q(c)
    return (i,j,m,*x,*(ab or [0,0]),c.numerator,c.denominator)
def emit(v):
    print(len(v),file=f)
    for k,c in sorted(v.items()):print(*row(k,c),file=f)
D=1
with open('top.txt','w') as f:
    print(len(S.piv),file=f)
    for k,(v,pre) in sorted(S.piv.items()):
        z={}
        for u,c in pre.items():add(z,M.transfer(u,True),c)
        assert min(v)==k and v[k]==1
        emit(v);emit(z)
        D=lcm(D,*(c.denominator for c in list(v.values())+list(z.values())))
print('H3 pivots',len(S.piv),'denominators',D)
H,_=compute(M,True)
assert [sum(not char(k) for k in H[n]) for n in (2,3)]==[26,1]
with open('h2.txt','w') as f:
    for k,v in H[2].items():
        if char(k):continue
        z={}
        for u,c in v.items():add(z,M.transfer(u,True),c)
        d=lcm(*(Q(c).denominator for c in z.values()))
        emit({k:d*c for k,c in z.items()})
with open('h3.txt','w') as f:
    [v]=[v for k,v in H[3].items() if not char(k)]
    z={}
    for u,c in v.items():add(z,M.transfer(u,True),c)
    d=lcm(*(Q(c).denominator for c in z.values()))
    emit({k:d*c for k,c in z.items()})
