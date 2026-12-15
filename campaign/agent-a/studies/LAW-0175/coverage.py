"""Post-score check of B #384. No data selected."""
from fractions import Fraction as F
from flint import arb as A,ctx
ctx.prec=160
W=lambda g,h:15*g-44+3*h
p=24*A.pi()
print('Ngen W M²ℓ² QCD b0 b1')
for g in range(1,10):
    b=11-F(4*g,3)
    c=102-F(76*g,3)
    print(g,W(g,0),(W(g,0)/p).str(12),b,c)
    if g==8:assert -b/c==F(1,302)
print('simultaneous 3 minimal & 8 within 1%, common gauge shift')
low=(p*99/100-76)/12
high=(p*101/100-76)/12
assert low<-A(1)/12<high<A(7)/6
print('8 alone',low.str(12),high.str(12))
print('joint lower open -1/12, upper inclusive',high.str(12))
print('8 exact only',((p-76)/12).str(12))
for g in range(3,9):
    h=5*(8-g)
    assert W(g,h)==76
    print('degeneracy',g,h,W(g,h))
print('alpha fixed point',(4*A.pi()/302).str(12))
