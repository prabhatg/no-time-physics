"""Conditional lower bound on the six-point statistic from monotonicity and interval arithmetic."""
from flint import arb,ctx
ctx.prec=160
data=[list(map(arb,l.split())) for l in open('desi.dat').read().splitlines()[1:]]
def pulls(k):
    r=[]
    q=arb(k)/1000
    for z,m,h,u,w,v in data:
        l=(1+z).log()
        F=(1+z)*l if k==1000 else (1+z)*(((q-1)*l).exp()-1)/(q-1)
        r.append((m-h*F)/(u-2*F*w+v*F**2).sqrt())
    return r
def sq(r):
    return sum(t*t for t in r if t>0)
x=pulls(1050)
print('split at q=1.05',*[t.str(9) for t in x])
assert all(-100*t>a for t,a in zip(x,[42,149,371,106]))
assert 100*x[5]>416
half=arb('8.41')
assert (-half).exp()*(1+half+half**2/2)<arb('.01')
# Check both exterior rays plus every closed cell with outward errors.
p=pulls(0)
lower=arb('34.66')
assert sq(p)>lower
for k in range(1,1501):
    r=pulls(k)
    assert all(x>y for x,y in zip(p,r))
    assert sq([-x for x in p])+sq(r)>lower
    p=r
assert sq([-x for x in p])>lower
print('99% gate <16.82, conditional chi-square >34.66 for all real powers')
