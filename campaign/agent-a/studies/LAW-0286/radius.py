from fractions import Fraction as F
from math import factorial as fac,prod
from flint import arb,ctx
ctx.prec=150
def ar(u):return arb(u.numerator)/u.denominator
def budget(n,j):
    r=4*j
    chords=sum(fac(r)//prod(fac(2*t)**2 for t in (a,b,j-a-b)) for a in range(j+1) for b in range(j+1-a))
    assert chords<=6**r and (j!=1 or chords==18)
    V,R=F(24,120),F(48,30)
    total=0
    for z in range(j+1):
        for y in range((r-4*z)//2+1):
            x=r-4*z-2*y
            a=n-j-x//2
            o=3*n-a-x-y-z
            if min(a,o)<0:continue
            count=fac(3*n)//prod(map(fac,[a,x,y,z,o]))
            facets=16**(a+x+y+3*z)
            cost=F(4**(4*n)*count*facets*chords,75**a)
            cost*=F(16,75)**x*(R**2*2**4/2)**y*(R**4*(2**8 if j==1 else 8**4)/24)**z
            total+=cost
    print('n',n,'order',r,'class words',chords,'budget',total)
    return total
P=F(68319313920,75**4);Q=F(1249043615318016,75**5)
B={j:budget(4,j) for j in range(1,5)}
assert B[1]>=Q
print('Z4/Z0',ar(Q/P).str(15),'coherent relative to direct',ar(1-Q/F(3128481021952,5859375)).str(15))
def loss(q):return sum(B[j]*F(1,2**(4*j*q)) for j in range(2,5))
def slope(q):return sum(j*B[j]*F(1,2**(4*(j-1)*q)) for j in range(2,5))
q=next(i for i in range(100) if loss(i)<P)
m=next(i for i in range(100) if slope(i)<Q)
for j in sorted({q-1,q,13,m-1,m}):
    print('q',j,'tail/anchor',ar(loss(j)/P).str(10),'derivative error/Q',ar(slope(j)/Q).str(10))
def bounds(q,r):
    a=P-loss(q)-r
    b=P+Q*F(1,2**(4*q))+loss(q)+r
    assert ar(a)>0
    print('scaled enclosure q',q,ar(a).str(12),ar(b).str(12))
bounds(q,0)
u=next(i for i in range(200) if F(258048**16,2**(4*i))+loss(q)<P)
print('finite t exponent',u)
bounds(q,F(258048**16,2**(4*u)))
print('monotone exponent',m,'derivative lower',ar(Q-slope(m)).str(12))
print('test delta from anchor at k=2^-m',ar(Q*F(1,2**(4*m))-loss(m)).str(12),ar(Q*F(1,2**(4*m))+loss(m)).str(12))
