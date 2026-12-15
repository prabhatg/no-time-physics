"""Infinite cubic lattice via an elliptic integral in axial momentum."""
from flint import acb,arb as A,ctx
ctx.prec=192
def infinite(r):
    pi=A.pi()
    def f(t,analytic):
        z=4+4*(t/2).sin()**2
        if analytic and not z.real>4:
            return acb('nan')
        return (t*r).cos()*(16/(z*z)).elliptic_k()/z
    pts=[A(2)**k for k in range(-45,2)]+[pi]
    # |omitted integral| <= eps*[2+log(3/eps)]/(4*pi).
    eps=pts[0]
    assert eps*(2+(3/eps).log())/(4*pi)<A('1e-13')
    z=sum(acb.integral(f,a,b,rel_tol=1e-15,abs_tol=1e-16,eval_limit=2500) for a,b in zip(pts,pts[1:]))
    assert z.imag.contains(0)
    return z.real*2/(pi*pi)+A(0,'1e-13')
