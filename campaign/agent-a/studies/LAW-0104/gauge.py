"""Gauss-reduced open ladder. P(x,z) = i^|x&z| X^x Z^z."""
from itertools import product
from collections import defaultdict
import numpy as np
def bit(i):return 1<<i
def mask(edges):return sum(map(bit,edges))
def ladder(L,sector=0,detach=False):
    E=3*L+1
    ends=[(2*i,2*i+1) for i in range(L+1)]
    ends+=[(2*i+j,2*i+j+2) for j in (0,1) for i in range(L)]
    stars=[tuple(i for i,tail in enumerate(ends) if v in tail) for v in range(2*L+2)]
    squares=[(i,i+1,L+1+i,2*L+1+i) for i in range(L)]
    anchors=[0,L,L//2,1]
    patches=squares+stars+[stars[2*v]+(E+i,) for i,v in enumerate(anchors)]
    g=[-1 if sector and i in (0,2*L) else 1 for i in range(len(stars))]
    H={}
    for i in range(E):
        H[0,bit(i)]=16+3*i%9
        H[bit(i),0]=29+7*i%13
    for i,s in enumerate(stars):H[0,mask(s)]=-g[i]*(23+5*i%11)
    for i,s in enumerate(squares):H[mask(s),0]=-31-3*i%7
    for i,r in enumerate(anchors):
        H[bit(E+i),0]=[43,57,33,62][i]
        if i!=3:H[0,bit(E+i)]=[18,27,16][i]
        if i!=1 or not detach:H[0,bit(E+i)+bit(r)]=[32,39,34,9][i]
    return H,patches,stars,g,squares,ends
def basis(patches):
    words=set()
    for patch in patches:
        m=mask(patch)
        sub=[0];u=m
        while u:
            sub.append(u)
            u=(u-1)&m
        words.update(product(sub,repeat=2))
    return sorted(words-{(0,0)})
def comm(H,B):
    rows=defaultdict(dict)
    for j,(u,v) in enumerate(B):
        s=(u&v).bit_count()
        for (x,z),c in H.items():
            if ((x&v).bit_count()+(z&u).bit_count())%2:
                a,b=x^u,z^v
                exponent=(x&z).bit_count()+s+2*(z&u).bit_count()-(a&b).bit_count()
                rows[a,b][j]=c if exponent%4==1 else -c
    assert all(sum(c*H.get(B[i],0) for i,c in r.items())==0 for r in rows.values())
    return rows
def export(L,sector):
    H,patches,stars,g,squares,ends=ladder(L,sector)
    with open(f'ladder{L}_{sector}.dat','w') as f:
        print(L,len(H),len(g),mask(squares[-1]),file=f)
        for (x,z),v in H.items():print(x,z,v,file=f)
        for s,v in zip(stars,g):print(mask(s),v,file=f)
if __name__=='__main__':
    for p in [(1,0),(2,0),(3,0),(5,0),(5,1)]:export(*p)
