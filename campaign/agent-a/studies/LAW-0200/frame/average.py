"""Robustness to all nonnegative bilinear endpoint weights."""
from flint import arb as A,ctx
ctx.prec=130
def interval(u,v):
    return A(int(u)+int(v),int(v)-int(u))/(2*10**9)
for line,line2 in zip((s for s in open('result.log') if s.startswith('shear')),open('curvature.log'),strict=True):
    k,w,l,*pairs=line.split()
    n,b,h,*_=map(int,line2.split())
    assert n==int(w)
    c=interval(*pairs[2:4])
    a=2*A.pi()/n
    t=a*a*c/16
    b=interval(b,b+1)
    h=interval(h,h+1)
    r=(b+h)/t
    assert b>t and r>1
    print(n,int((r*1000).floor().unique_fmpz()),int((b/t*1000).floor().unique_fmpz()))
