"""Exact Fock count, resolvent brackets and large-g coefficients for island.md."""
from math import comb, factorial
from fractions import Fraction as F
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR

M = 32
active = 2 + 2**M + sum(comb(M,r)*(2**r + 2**(M-r)) for r in range(1,M))
assert active == 2*3**M - 2**M
print("Fock dimension, linked, unlinked", 4**M, active, 4**M-active)

# Exact coefficients of the resolvent moments in each charge sector.
def moment(r,j):
    return F(sum(comb(r,k)*(r-2*k)**j for k in range(r+1)), 2**r)

for r in range(M+1):
    assert [moment(r,j) for j in range(5)] == [1,0,r,0,3*r*r-2*r]
    s=M-r
    q=moment(r,4)+moment(s,4)+moment(r,2)*moment(s,2)
    assert q==3*M*M-2*M-5*r*s
    assert F(q-M*M-F(M*M,4),2)==F(7*M*M,8)-M-F(5*r*s,2)
for j in range(M+1):
    on=F(sum((-1)**k*comb(M,k)*(M-2*k)**j for k in range(M+1)), 2**M)
    assert on==(0 if j<M else factorial(M))
print("leading charged, neutral coefficients", F(5*(M-1),2), factorial(M))

# Input x=p/d, units t=1. R_r, or R_M +/- C_M.
def resolvent(p,d,r,sign=0):
    return F(d,2**r)*sum(F(comb(r,j)*(1+sign*(-1)**j),p-(r-2*j)*d)
                          for j in range(r+1))

def bracket(g,sign):
    # sign +1 and -1 are neutral reflections on the hypercube.
    # sign 0 is the lightest charged branch.
    def positive(p,d):
        assert p>M*d
        if sign:
            return g*g*resolvent(p,d,M,sign)>F(p,d)
        return g*g*resolvent(p,d,1)*resolvent(p,d,M-1)>1
    lo,hi,d=g,2*g,1
    assert positive(lo,d) and not positive(hi,d)
    for _ in range(288):
        lo,hi,d=2*lo,2*hi,2*d
        mid=(lo+hi)//2
        if positive(mid,d):
            lo=mid
        else:
            hi=mid
    assert positive(lo,d) and not positive(hi,d)
    return F(lo,d), F(hi,d)

def outward(q,rounding):
    with localcontext() as ctx:
        ctx.prec=13
        ctx.rounding=rounding
        return str(Decimal(q.numerator)/Decimal(q.denominator))

for g in (100,1000):
    print("g/t",g)
    plus,minus,unit=(bracket(g,i) for i in (1,-1,0))
    assert plus[0]>minus[1]>minus[0]>unit[1]>M
    for name,other,scale in (("neutral",minus,F(factorial(M),g**(M-1))),
                              ("charged",unit,F(5*(M-1),2*g**3))):
        a,b=plus[0]-other[1],plus[1]-other[0]
        assert b-a<a/10**16
        for label,z in (("gap/t",1),("gap/leading",scale)):
            print(name,label,outward(a/z,ROUND_FLOOR),outward(b/z,ROUND_CEILING))
    p=F(M*M,g*g)
    # 7071/10000 < 1/sqrt(2) by squaring.
    c=F(7071,10000)
    assert 2*c*c<1 and c*(1-p)>p
    print("neutral and charged transition weights above",
          outward((1-2*p)**2,ROUND_FLOOR),
          outward((c*(1-p)-p)**2,ROUND_FLOOR))
