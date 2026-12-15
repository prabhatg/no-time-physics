"""Independent rational validation of sufficient inequalities. No proposer imports."""
import csv
from fractions import Fraction as F
from math import factorial
assert __debug__
# Return and resolvent controls
H=sum(F(1,j) for j in range(1,151))
assert H < 6
assert F(2,3)*(1+F(2,4)) <= 1
assert F(4,9)*(1+(H+2)/4)+F(200,3*4*150) < F(3,2)
assert sum(F(12**j,factorial(j)) for j in range(32)) > 150001
assert F(4,9)*(1+F(12+2,4)) <= 2
# Independently bound sinh x by first 3 terms and a geometric tail.
def sinh_up(x):
    return x+x**3/6+x**5/120+x**7/5040/(1-x*x/72)
def ceil(a):
    return -(-a.numerator//a.denominator)
with open('endpoints.csv') as f:
    rows=list(csv.reader(f))
assert rows[0]==['N','u100000','t100000','r1000','c_million']
assert len(rows)==898
print("N r1000 old old_phase_only radial_only_old_row return_only both_no_phase all  [c ceilings, millionths]")
wins=[0]*6
best=0
minimum=2000
for n0,row in enumerate(rows[1:],128):
    n,U,T,r,C=map(int,row)
    assert n==n0
    u,t=F(U,100000),F(T,100000)
    alpha=F(3*n,10000)
    assert 0 < alpha < 1 and 0<t<=1 and 2*t*t >= 1+alpha
    assert 0<u<1 and u**4 >= F(1,n)+F(3,20000)
    q=u*F(101,100)
    h=u*u*F(101,100)**4
    assert 0<q<1 and 1500<r<2000
    assert (1-q)/100-sinh_up(F(r,20000))**2 > F(1,100000)
    costs=[F(4*n,10000)*x for x in (24,24*t,24*h,2,2*h,2*h*t)]
    assert costs[0]>1 and all(v<1 for v in costs[2:])
    assert C==ceil(costs[-1]*10**6) and C<10**6
    wins=[w+int(v<1) for w,v in zip(wins,costs)]
    minimum=min(minimum,r)
    best=max(best,C)
    if n in (128,256,512,1024):
        print(n,r,*[ceil(x*10**6) for x in costs])
print('successes from 897 for old, old+phase, old+hinge, return, return+hinge, all',*wins)
print('minimum r1000, maximum c_million',minimum,best)
# Post-plan monotone block. n u(n)^2 = sqrt(n+3 n^2/20000).
assert F(18321,100000)**4 >= F(1,1024)+F(3,20000)
assert (1-F(18321,100000)*F(101,100))/100-sinh_up(F(1801,20000))**2 > F(1,100000)
squared=lambda n: (F(8,10000)*F(101,100)**4)**2*(n+F(3*n*n,20000))
assert squared(90000)<F(96,100)**2
assert squared(100000)>1
print("1024..90000 r1000=1801 c<.96, N=100000 control fails")
# New meter budget. Bound return sum by direct path counts plus a telescoping tail.
from math import comb
def ret(j):
    return F(sum(comb(j,2*h)*comb(2*h,h)*4**(j-2*h) for h in range(j//2+1)),6**j)
P=sum(ret(j)**4/j for j in range(1,51))+F(1,8*50**2)
assert P<F(248,1000)
R=F(150,151)*sum(F(comb(4,h),81*factorial(h)) for h in range(3))
budget=F(248,1000)+F(1,150)-R
assert 2*128*budget < 41 < 48*F(15,16)**2 < 2*256*budget
assert 2+5+F(41,96)<8
print('open fine boxes, Haar entropy test passes through N=128, insufficient N=256')
