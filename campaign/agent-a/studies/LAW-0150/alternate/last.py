"""Last regular vertex in each factor. Contract y first, then x."""
import ambient as am
from functools import cache
@cache
def hom(x,a):
    allowed=[j for j in range(4) if x[j]>=0]
    mask=1<<allowed[-1] if allowed else 0
    h=() if not a&mask or mask==a else ((a^mask,am.sign((a&(mask-1)).bit_count())),)
    p=(15,) if not allowed and a==15 else ((1,2,4,8) if len(allowed)==4 and a==8 else ())
    return h,p
def H(v):
    out=am.defaultdict(int)
    for (i,j,k,x,a,b),c in v.items():
        h,inc=hom(x[4:],b)
        for t,s in h:out[i,j,k,x,a,t]+=am.sign(a.bit_count()-1)*s*c
        if inc:
            for t,s in hom(x[:4],a)[0]:
                for r in inc:out[i,j,k,x,t,r]+=s*c
    return {u:c for u,c in out.items() if c}
am.hom=hom
am.H=H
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
