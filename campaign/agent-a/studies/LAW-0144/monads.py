"""Rank certificates for explicit section maps on the Fermat quintic over Q."""
from itertools import combinations_with_replacement
from hashlib import sha256
from math import comb
P=1009
def mons(d):
    return [tuple(t.count(i) for i in range(5)) for t in combinations_with_replacement(range(5),d)]
def entry(i,j,m):
    return int.from_bytes(sha256(str((i,j,m)).encode('ascii')).digest(),'big')%P
def certificate(b,c):
    assert len(b)-len(c)==3 and sum(b)==sum(c) and min(c)>max(b)
    assert sum(i*i for i in c)-sum(i*i for i in b)==20
    net=sum(i**3 for i in c)-sum(i**3 for i in b)
    assert 5*net%6==0
    # Matrix of H0(B)->H0(C) with x4^5 eliminated.
    rows=[(i,m) for i,d in enumerate(c) for m in mons(d) if m[4]<5]
    cols=[(j,m) for j,d in enumerate(b) for m in mons(d)]
    R={r:k for k,r in enumerate(rows)}
    M=[[0]*len(cols) for row in rows]
    for l,(j,m) in enumerate(cols):
        for i,e in enumerate(c):
            for n in mons(e-b[j]):
                v=tuple(a+t for a,t in zip(n,m));w=entry(i,j,n)
                if v[4]<5:M[R[i,v]][l]+=w
                else:
                    assert v==(0,0,0,0,5)
                    for h in range(4):M[R[i,tuple(5*int(t==h) for t in range(5))]][l]-=w
    det=1
    for k in range(len(cols)):
        p=next(t for t in range(k,len(rows)) if M[t][k]%P)
        M[p],M[k]=M[k],M[p]
        det=det*M[k][k]%P
        inv=pow(M[k][k],-1,P)
        for row in M[k+1:]:
            f=row[k]*inv%P
            if f:
                for j in range(k,len(cols)):row[j]=(row[j]-f*M[k][j])%P
    assert det and len(rows)-len(cols)==5*net//6
    print(b,'->',c,'shape',len(rows),len(cols),'full column rank, pivot product mod',P,det,'net',5*net//6)
for b,c in [([1,1,1,3,3],[4,5]),([1,1,2,2,2],[3,5]),([1,1,2,2,3,3],[4,4,4]),
            ([1,2,2,2,2,2],[3,4,4]),([2]*8,[3,3,3,3,4])]:
    certificate(b,c)
