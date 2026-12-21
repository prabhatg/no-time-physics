"""Integrated angular projections for an invariant smeared Yukawa benchmark."""
from flint import arb as R, acb, ctx
ctx.prec=210
one=R(1)
pi=R.pi()
def integrate(fun):
    z=acb.integral(lambda t,analytic:fun(t),0,160,abs_tol=1e-40,rel_tol=1e-40)
    assert z.imag.contains(0)
    return z.real+R(0,'1e-58')
def f(r):return (-1-r).exp()/(1+r)
def direct(c,d):
    return integrate(lambda r:r*f(r)**2*(c-2*d*r*(1+1/(1+r))))
J=integrate(lambda v:v*(-2-v).exp()/(v+2)**2)
def fmt(y):return y.str(14)
print('radial momentum, proper time doubled')
print(fmt(direct(1,0)),fmt(J))
assert abs(direct(1,0)-J)<R('1e-30')
for frame in [0,1]:
    A=1+R(frame)/4
    T=direct(A,one/4+R(frame)/8)
    S=direct(A,one/4+R(frame)/24)
    assert abs(2*T-J)<R('1e-30') and abs(6*(S-T)-frame*J)<R('1e-30')
    coeff=(S-T)/(16*pi*pi)
    for y in [one/10,one/3]:
        print(frame,fmt(y),fmt(y*y*T/(16*pi**2)),fmt(y*y*S/(16*pi**2)),fmt(y*y*coeff))
    print('difference in inverse spatial minus temporal coefficients',fmt(coeff*(one/9-one/100)))
    if frame:assert coeff>0
    else:assert coeff.contains(0)
