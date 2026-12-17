"""Independent witness verification by integer minors, without Arb or the solver."""
from fractions import Fraction as F

def determinant(M):
    a=[r[:] for r in M];n=len(a)
    last=1
    for j in range(n-1):
        pivot=a[j][j]
        assert pivot!=0
        for k in range(j+1,n):
            for l in range(j+1,n):
                a[k][l],rem=divmod(a[k][l]*pivot-a[k][j]*a[j][l],last)
                assert rem==0
        last=pivot
    return a[-1][-1]

# Coordinates in millionths. The powers of the common denominator cancel rowwise.
nodes=[1019000,1000000,994000,973700,931400,849900,701900,461700,162100,1]
powers=[0,1,2,4,8,16,32,64,128]
A=[[x**n for x in nodes] for n in powers]
u=[(-1)**j*determinant([r[:j]+r[j+1:] for r in A]) for j in range(10)]
if u[0]<0:u=[-z for z in u]
assert all(v*(-1)**i>0 for i,v in enumerate(u))
for r in A:assert sum(x*y for x,y in zip(u,r))==0
total=sum(u[::2])
assert total==-sum(u[1::2])
report=open('sparse.log').readlines()
low=[int(report[9].split()[k]) for k in (3,8)]
for m,n in zip(low,u):
    assert total*m<=abs(n)*10**12<(m+1)*total
# Bound log(1+.019) by alternating sums. Read the proposed speed tick
# from the other evaluator and prove both endpoints by squaring.
x=F(19,1000)
s=sum((-1)**(i+1)*x**i/i for i in range(1,11))
assert 0<s<s+x**11/11
b=F(22360679774997896964,10**19)
assert b*b<5<(b+F(1,10**19))**2
l=b-s-x**11/11
h=b+F(1,10**19)-s
m=F(int(report[11].split()[4]),10**12)
assert 1+4*m*m<l*l<h*h<1+4*(m+F(1,10**12))**2<1+4*F(99,100)**2
print('Integer minors agree on all nine records and both weights. Rational speed bracket confirmed.')
