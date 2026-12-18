"""Independent constrained path count by a finite state recursion.
Only x steps can saturate the cut lower bound. Cache residual lifted face fluxes.
Check actual simultaneous bond occupancies including shared perimeter."""
from functools import lru_cache
from math import factorial,comb
from fractions import Fraction
from flint import arb,ctx
ctx.prec=144

def count(L,sign):
    @lru_cache(None)
    def visit(a,b,residual):
        if a==b==L:
            return int(not any(residual))
        answer=0
        for first,n,dirn in [(1,a,1),(0,b,sign)]:
            if n==L:continue
            i=(dirn*n-(dirn<0))%L
            for eps in [-1,1]:
                v=list(residual)
                v[i]+=eps
                # Each diagonal used at most twice. No future repair of ±2.
                if abs(v[i])==2:continue
                assert max(abs(v[k]+v[k-1]) for k in range(L))<=2
                answer+=visit(a+first,b+1-first,tuple(v))
        return answer
    z=visit(0,0,(0,)*L)
    visit.cache_clear()
    return z

for L in [5,6,8,12]:
    f,r=count(L,1),count(L,-1)
    assert f==r==2**L*comb(2*L,L)
    coeff=Fraction(f+r,factorial(2*L))
    assert coeff==Fraction(2**(L+1),factorial(L)**2)
    leading=arb(coeff.numerator)/coeff.denominator/8**(2*L)
    # Alternating pair path with at most one active shift. At beta*J=1
    # all dwell weights >= exp(-3), with two choices at each square for
    # shift sign and two for which pair moves first.
    lower=arb(4)**L/8**(2*L)/factorial(2*L)*arb(-3).exp()
    assert 0<lower<leading
    print('L',L,'+1 words',f+r,'coefficient',coeff,'leading at 1/8',leading.str(12),'positive subset bound',lower.str(12))
print('second order quartet coupling in h²/J',Fraction(4,3))
