"""Arb enclosures of the zeroth and first outer moments on the slit disk."""
from spectrum import A,C,pi,P,c,U,tail,ctx,detail
from flint import acb
# 302 Bernstein certificate brackets the first lip root. Recheck endpoints.
lo=A('1.5102146442219');hi=A('1.5102146442221')
def poly(y):
    t=A(0)
    for b,d in reversed(P[1]): t=-y*t+d
    return t
assert poly(lo)<-tail and poly(hi)>tail
R=16
# Quadrature on a fixed circle, then bound the arc-radius change.
s=A('1.510214644222')
T=lo.union(hi)
B=1/lo+sum((abs(b)+4*abs(d))*hi**j for j,(b,d) in enumerate(P[1]))+tail
D=1/lo**2+sum((j*(abs(b)+4*abs(d))+abs(d))*hi**j/lo for j,(b,d) in enumerate(P[1]))+tail
assert U*B/R<A('.5')
L=1+c*U/(1-U*B/R)
print('bounds');detail(B,D,L)
# Precise circle integration via acb calculus. Tail from dropping degree 32 onward.
err=sum((abs(b)+4*abs(d))*hi**j for j,(b,d) in enumerate(P[1]) if j>=32)+tail
assert err<A('1e-37')
ctx.prec=144
for j in [0,1,2]:
    def func(z,analytic):
        logw=C(s.log())+C(0,1)*z
        w=logw.exp()
        t=C(0)
        for b,d in reversed(P[1][:32]):t=t*w+b+d*logw
        x=t+1/w
        return (x+c*R*(1+U*x/R).log(analytic=analytic))/w**j
    v=acb.integral(func,0,pi,abs_tol=1e-17,rel_tol=1e-17,eval_limit=60000).real/pi
    # Lipschitz on real radii as the lip argument runs 0..pi.
    pad=L*(err+(D+j*B/lo)*(hi-lo))/lo**j
    a=v+A(0,pad.upper())
    assert a.is_finite() and a.rad()<A('1e-9')
    print('moment',j,a.str(15))
