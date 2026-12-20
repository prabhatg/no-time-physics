"""Exact pole and damping test after the registered matched comparisons."""
from order import exact,pairs,Q
from flint import fmpz_mat
def witness(a,b,n):
    w=[]
    for t in (a,b,a):w.extend(range(len(w)+t-1,len(w)-1,-1))
    # Pad by an antichain incomparable to the whole block.
    return [j+n-len(w) for j in w]+list(reversed(range(n-len(w))))
def matrix(p,mu=Q(1,16)):
    n=len(p);D=2**max(n,7)
    A=fmpz_mat(n,n)
    for j in range(n):
        A[j,j]=int((-Q(1,2)-mu)*D)
        for i in range(j):
            if p[i]<p[j]:
                k=sum(p[i]<p[h]<p[j] for h in range(i+1,j))
                A[i,j]=A[j,i]=(D>>(k+2))*(1-2*k+k*(k-1)//2)
    return A,D
for a,b in [(9,3),(32,4),(33,4),(36,4),(48,4)]:
    mu=Q(a,64 if b==4 else 16)-Q(1,2)
    for n in sorted(set([2*a+b]+([30,50,80] if b==3 else []))):
        p=witness(a,b,n)
        A,D=matrix(p,mu)
        v=fmpz_mat(n,1,[1]*a+[0]*b+[-1]*a+[0]*(n-2*a-b))
        assert A*v==fmpz_mat(n,1) and A.det()==0
        print('a b n mu nullity',a,b,n,mu,n-A.rank())
for n in [21,42,50,63,80]:
    p=[]
    while len(p)+21<=n:
        p+=[i+n-21-len(p) for i in witness(9,3,21)]
    p+=list(reversed(range(n-len(p))))
    A,_=matrix(p)
    print('extensive n nullity',n,n-A.rank())
    assert n-A.rank()>=n//21
for x,y in pairs:
    for delta in [Q(1,128),Q(1,16),Q(1,2)]:
        z=[]
        for w in (x,y):
            A,D=matrix(list(map(int,w)))
            B=A*A;H=(delta*D)**2
            assert H.denominator==1
            for i in range(len(w)):B[i,i]+=int(H)
            assert B.det()>0
            z.append(int(B.det()))
        print('damped',x,y,delta,'squared ratio',Q(z[1],z[0]),'ratio %.11g'%(z[1]/z[0])**.5)
