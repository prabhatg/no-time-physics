from shared import get
from geometry import member,D
from masks import thermal
import numpy as np
from math import comb
from fractions import Fraction as F

def choose(k,n):
    return 2 if 5**n >= 9**(n-k) else 4

def gate(d,x,y,c=1):
    # x count in role of size h, y count in role of size c*h
    return -1 if not x*y else int(y*9**d*2**(d//2)<=c*x*10**d<=y*11**d*2**(d//2))

def zone(v):
    t,x,*z=map(int,v)
    t-=D
    x+=3*D//4
    if 4*abs(t)>=x or any(abs(a)>=D//4 for a in z):return -1
    q=(8*x)**2-(8*t)**2
    for j,(l,r) in enumerate([(2,6),(6,10)]):
        if (l*D)**2<q<(r*D)**2:return j
    return -1

def row(d,n,r):
    xyz,R=get(d,n,r)
    perm=np.random.default_rng([203,n,r]).permutation(n)
    P=np.rint(xyz*D).astype('int64')
    h=n//8
    cal,S,M,L,E,H=np.split(perm,[h,2*h,3*h,4*h,6*h])
    assert sorted(np.concatenate([cal,S,M,L,E,H]))==list(range(n))
    k=sum(int(R[a,b] or R[b,a]) for a,b in cal.reshape(-1,2))
    dim=choose(k,h//2)
    def occ(ids,b,echo=False):
        return sum(member(P[i],b,echo) for i in ids)
    Z=[zone(P[j]) for j in H]
    i,j=Z.count(0),Z.count(1)
    th=thermal(i,j)
    s,e=occ(S,0),occ(E,0,True)
    out=[d,n,r,k,dim,s,e,i,j,*th[:3]]
    flags=[int(dim==d),*th[3:]]
    for b in (1,-1):
        m,l=occ(M,b),occ(L,b)
        out+=[m,l]
        for t in (dim,d):
            a,c=gate(t,s,m),gate(t,l,e,2)
            flags+=[a,c,min(a,c),min(a,c,*th[3:],int(dim==d) if t==dim else 1)]
    return out+flags

def pmf(n,p):
    return [comb(n,i)*p**i*(1-p)**(n-i) for i in range(n+1)]

def ideal(d,n):
    h=n//8
    p=F(12,25)**d
    s,m,e=pmf(h,p),pmf(h,p/2**(d//2)),pmf(2*h,F(6,25)**d)
    def win(x,y,c):
        return sum(a*sum(b for j,b in enumerate(y) if gate(d,i,j,c)==1) for i,a in enumerate(x))
    t,l=win(s,m,1),win(m,e,2)
    g=sum(a for k,a in enumerate(pmf(h//2,F(1,2 if d==2 else 10))) if choose(k,h//2)==d)
    assert 0<t*l<=l<=1-e[0]
    return [int(a*10**7) for a in (g,1-e[0],t,l,g*t*l)]

if __name__=='__main__':
    print('d n r comparisons dhat S E near far temp100 temp150 temp199 M copy revM revcopy dim lapse agree T L TL all T0 L0 TL0 all0 revT revL revTL revAll revT0 revL0 revTL0 revAll0')
    for d in [2,4]:
        for n in [128,256,512,1024]:
            for r in [0,*range(12000,12032)]:
                print(*row(d,n,r))
