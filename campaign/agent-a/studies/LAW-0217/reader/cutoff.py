from flint import arb as A,ctx
from fractions import Fraction as F
from math import gcd
import z3 as z
ctx.prec=190
# Integrate b²(x+yb)^3 db exactly at arbitrary precision with intervals.
def piece(x,y,l,h):
    return (x**3*(h**3-l**3)/3+3*y*x**2*(h**4-l**4)/4
            +3*x*y**2*(h**5-l**5)/5+y**3*(h**6-l**6)/6)
def gap(M):
    s=A(0)
    for n in range(3,M+1):
        a=A(1)/n
        l=2-A(4)/(n+1)
        c=2-A(4)/(n+2)
        upper=(A(1),-a) if n==3 else (2*a,A(0))
        v=piece(*upper,l,A(2))-piece(A(2),-1-a,l,c)-piece(A(2)/(n+1),A(1)/(n+1)-a,c,A(2))
        assert v>0
        s+=v
    rem=A(1024)/(15*(M+1)**4)
    return 4*s/45+A(0,rem)
sat=A(196)/135
soft=A(76)/45
a=gap(128)
b=gap(4096)
assert a.contains(b)
print('coefficient multiples of C0, hard saturated and hard nearest',sat.str(15),(sat+b).str(15))
print('gap correction and relative change',b.str(15),(b/sat).str(15))
print('window (0,2], nearest',soft.str(15))
assert b>0 and b<A('.1')
# Integer shear test grid, denominator ≤50.
total=0
for d in range(2,51):
    for B in range(d+1,2*d):
        for U in range(B):
            m=1
            if U<=2*d-B:k=1
            elif U>=d:k=0
            else:
                m=(B+2*d)//U;k=-1
            lifted=m*U+k*B
            assert d<=lifted<=2*d
            # Any larger n has effective height ≤2d/n < lifted/m.
            for n in range(1,2*m+1):
                high=(2*d-n*U)//B
                for j in (high,high-1):
                    v=n*U+j*B
                    if v>=d and gcd(n,j)==1:
                        assert v*m<=lifted*n
            total+=1
print('exhaustive finite rational shear checks',total)
u=z.Real('u')
B=z.Real('b')
n=z.Int('n')
s=z.Solver()
s.add(B>1,B<2,u>2-B,u<1,n==4,n*u-B>1,n*u-B<2,(n+1)*u>B+2)
assert s.check()==z.sat
print('visible nearest unsaturated at n=4',s.check())
s.add(B==z.Q(3,2),u==z.Q(3,4))
assert s.check()==z.sat
print('example b,u 3/2 3/4',s.check())
# For b=3/2 and u=3/4, k=−1 gives n=4, B'=3/2.
