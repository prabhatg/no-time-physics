"""Exact degree obstructions and complete enumeration of a conditional reference."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations
from math import comb, factorial, sqrt
from functools import lru_cache

def zero(n): return [[0 for _ in range(n)] for _ in range(n)]

@lru_cache(None)
def coefficients(q,N):
    # Single common denominator q**(N+1), epsilon=1/q
    return [sum(comb(n,j)*(q-1)**(n-j)*v for j,v in enumerate((1,-9,16,-8))
               if j<=n)*q**(N-n) for n in range(N+1)]

def order(seq):
    # Sort by increasing u, test v. Both tips are included.
    n=len(seq)
    C=zero(n)
    A=zero(n)
    for i in range(n):
        for j in range(i):
            if seq[j]<seq[i]:
                C[i][j]=1+sum(seq[j]<seq[h]<seq[i] for h in range(j+1,i))
                A[i][j]=int(C[i][j]==1)
    return A,C

def mul(T,col):
    return [sum(T[i][j]*col[j] for j in range(i)) for i in range(len(T))]

def inv(T,d):
    # (I-T/d)^(-1) times a unit bottom source, scaled by d
    col=[d]
    for i in range(1,len(T)):
        a,b=divmod(sum(T[i][j]*col[j] for j in range(i)),d)
        assert b==0
        col.append(a)
    assert [d*v for v in col[1:]]==mul(T,col)[1:]
    return col[-1]

def read(seq,q):
    A,C=order(seq)
    n=len(A)
    F=coefficients(q,n-2)
    d=q**(n-1)
    T=[[F[c-1] if c else 0 for c in row] for row in C]
    powers=[]
    x=[1]+[0]*(n-1)
    for _ in range(n-1):
        x=mul(A,x)
        powers.append(x[-1])
    da=d*A[-1][0]-sum(T[-1][j]*A[j][0] for j in range(n))
    ad=d*A[-1][0]-sum(A[-1][j]*T[j][0] for j in range(n))
    two=sum(T[-1][j]*T[j][0] for j in range(n))
    return T,A,tuple(powers),da,ad,inv(T,d),two

def concrete(n,first):
    # n lower leaves, three upper events. Null coordinates in quarter units.
    ranges=[(1,1),(1,n),(n,n)] if first else [(1,1),(1,n-1),(n-1,n)]
    coords=[(0,0),(4*n+4,4*n+4)]
    coords.extend((4*j,4*(n-j+1)) for j in range(1,n+1))
    coords.extend((4*r+i,4*(n-l+1)+4-i) for i,(l,r) in enumerate(ranges,1))
    assert all(len(set(s))==len(coords) for s in zip(*coords))
    return tuple(y for x,y in sorted(coords))

def degree_test():
    z=Q(5,12)
    assert 35-84*z==0 and 70-252*z+165*z*z==Q(-305,48)
    for q in (1,2,3,4,5,16):
        e=Q(1,q)
        for n,r in [(3,35-84*e),(4,70-252*e+165*e**2)]:
            a,b=[read(concrete(n,first),q) for first in (True,False)]
            assert a[2]==b[2] and a[2][2]==n+2 and sum(a[2])==n+2
            assert a[3]==b[3]
            d=q**(n+4)
            assert a[5]-b[5]==e**4*r*d==e*(b[4]-a[4])
            if q in (1,16):
                print('n, q, G1, G2, gap, DA, AD1, AD2',n,q,
                      Q(a[5],d),Q(b[5],d),Q(a[5]-b[5],d),Q(a[3],d),Q(a[4],d),Q(b[4],d))

def extra(T,d):
    c=[1]+[0]*(len(T)-1)
    ans=[]
    for i in range(4):
        c=mul(T,c)
        if i>=2:
            a,b=divmod(c[-1],d**i)
            assert b==0
            ans.append(a)
    return tuple(ans)

def matched():
    x=Q(5,12)
    assert 285*x*x-140*x-7==Q(-761,48)
    for i,labels in enumerate([('1235476','1243576'),('2467315','2635714')]):
        # Every tip polynomial has degree <=8, so agreement on nine points certifies identity.
        for q in range(1,10):
            a,b=[read((0,)+tuple(map(int,p))+(8,),q) for p in labels]
            assert a[2:5]==b[2:5] and a[6]==b[6]
            e=Q(1,q)
            d=q**8
            g=Q(a[5]-b[5],d)
            y,z=[Q(l-r,d) for l,r in zip(extra(a[0],d),extra(b[0],d))]
            if i==0:
                assert g==38*e**6*(285*e**2-140*e-7)
                assert y==2*e**6*(5945*e**2-2660*e-133) and z==-1060*e**8
            else:
                assert g==y==7*e**5*(12*e-5) and z==0
            assert y+z==g
            if q==1: print('labels, powers, DA, AD, T2, G1, G2, delta T3, delta T4',
                           labels,*a[2:5],a[6],a[5],b[5],y,z)
    print('nine rational identity checks per pair passed')

def census(N,q):
    d=q**(N+1)
    M=factorial(N)
    n=N+2
    buckets=[defaultdict(list) for _ in range(7)]
    t,u=zero(n),zero(n)
    sd=sg=0
    for perm in permutations(range(1,N+1)):
        T,A,paths,da,ad,G,two=read((0,)+perm+(N+1,),q)
        sd+=da
        sg+=G
        for i in range(n):
            for j in range(i):
                t[i][j]+=T[i][j]
                u[i][j]+=A[i][j]
        three,four=extra(T,d)
        key2=(paths,da,ad,two)
        for B,key in zip(buckets,[paths,(paths,da),(paths,ad),(paths,da,ad),key2,
                                   key2+(three,),key2+(three,four)]):
            B[key].append((G,perm))
    # Aligned by u ranks. Means do not presume a coordinate-free product.
    dd=Q(u[-1][0],M)-Q(sum(t[-1][j]*u[j][0] for j in range(n)),M*M*d)
    x=[Q(1)]
    for i in range(1,n):
        x.append(sum(t[i][j]*x[j] for j in range(i))/(M*d))
    print('N, q, E[DA], E[D] E[A], E[G], inv(E[D])',N,q,Q(sd,M*d),dd,Q(sg,M*d),x[-1])
    for label,B in zip(('paths','paths+DA','paths+AD','paths+both','paths+both+T2','plus-T3','plus-T3+T4'),buckets):
        loss=Q(0)
        ambiguous=0
        worst=(0,None)
        for key,rows in B.items():
            size=len(rows)
            total=sum(v for v,p in rows)
            loss+=sum(v*v for v,p in rows)-Q(total**2,size)
            gap=max(rows)[0]-min(rows)[0]
            if gap:
                ambiguous+=size
                if gap>worst[0]: worst=gap,(key,min(rows),max(rows))
        if label=='paths':assert loss>0
        print(label,'groups, ambiguous, max gap, MSE, RMS',
              len(B),Q(ambiguous,M),Q(worst[0],d),loss/(M*d*d),'%.9g'%sqrt(loss/(M*d*d)))
        if label=='paths+both+T2' and worst[1] and q==1:print('example',worst[1])

if __name__=='__main__':
    degree_test()
    matched()
    for N in (6,7):
        for q in (1,16): census(N,q)
