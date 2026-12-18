"""Arb verification from integrated Taylor bounds. x=(q/Lambda)^2."""
from flint import arb as R,ctx
ctx.prec=160
def bounds(x,n=70):
    # truncation at odd degree n-1 below exp(-z), even n above
    assert x>0 and n%2==0
    f=term=R(1)
    for j in range(1,n+1):
        term=term*(-x)/(2*(2*j+1))
        if j==n:lo=(4+x)*f-4
        f=f+term
    return lo,(4+x)*f-4
lo,hi=R(4),R(16)
assert bounds(lo,4)[0]>0 and bounds(hi)[1]<0
for _ in range(52):
    mid=(lo+hi)/2
    a,b=bounds(mid)
    if a>0:lo=mid
    else:
        assert b<0
        hi=mid
l=bounds(lo)[0]
r=bounds(hi)[1]
assert l>0 and r<0
print('x bracket endpoints, lower R(left), upper R(right)')
print(*(i.str(20) for i in [lo,hi,l,r]))
print('q/Lambda bracket endpoints',lo.sqrt().str(20),hi.sqrt().str(20))
