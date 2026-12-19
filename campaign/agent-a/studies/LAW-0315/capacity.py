"""Exploratory finite-sample control using bounded survival losses, pooled over equal-law boosts."""
from flint import arb as A,ctx
ctx.prec=160
a=A('0.01');b=A('0.03')
kl=a*(a/b).log()+(1-a)*((1-a)/(1-b)).log()
tail=3*(-1536*kl).exp()
print('union upper',tail.str(12))
for n in [2,4,8]:
    values=[A(line.split()[5]) for line in open('pairs.log') if line.startswith('run '+str(n)+' ')]
    assert len(values)==1536
    # Broad rounding allowance for each stored log weight. No claim to certify floating kernels.
    x=sum(1-(-t).exp() for t in values)/len(values)
    assert x+A('1e-7')<a
    change=(-A(1)).exp()-(-A(n)*3/5).exp()
    assert change>3*b/2
    print('rho pooled loss min required rejection',n,x.str(10),(2*change/3).str(10))
