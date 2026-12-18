from math import factorial
from flint import arb, ctx
ctx.prec=256
for L in [5,6,8,12,24,48]:
    n=2*L
    # x hopping row and column sums <= 8h, beta h=1/8
    tail=arb(n+1)/n/factorial(n)
    ceiling=(2*tail).log1p()
    assert ceiling>0
    print(L,'Delta F (dimensionless) upper expression',ceiling.str(14),
          'ln upper',ceiling.log().str(12))
