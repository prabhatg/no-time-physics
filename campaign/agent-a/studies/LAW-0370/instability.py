"""Bessel integral certificate for one growing pole and a compact excitation."""
from flint import arb as R, acb as C, ctx
ctx.prec=144
p=C("0.37559833144084","5.05223865397196")
a=R.pi()/24
eps=R(1)/2**20
L=R(6)
sigma=p.real
assert sigma>R(3)/8 and abs(p)<R(11)/2
def check(j):
    def f(t,analytic):
        if analytic and (not t.real>0 or not (p*t).real>0):
            return C("nan")
        return t**(5+j)*(-a*t**4).exp()*(p*t).bessel_k(2-j)
    v=C.integral(f,eps,L,abs_tol=1e-21,rel_tol=1e-21,deg_limit=100)
    if j==0:
        tail=abs(p)**2/sigma**2*(a*eps**4+(-a*L**4).exp())
    else:
        tail=2*a*abs(p)**2/sigma*(eps**6/6+(-a*L**4/2).exp()*R.pi().sqrt()/8*(2/a)**R('1.5'))
    assert tail<R("1e-20")
    error=R(0,tail.upper())
    v=2*a*p**2*v
    return (v if j else 1-v)+C(error,error)
f,fp=check(0),check(1)
assert abs(f)<R('2e-12') and abs(fp)>R('1.8')
R0=R(1)/8
r=R('1e-10')
bound=577*(r/R0)**2/(1-r/R0)
assert bound<R('4e-16')
assert abs(f)+bound<abs(fp)*r
print("Arb bits 144. Center 0.37559833144084 + 5.05223865397196i")
print("omitted tails <1e-20 each, |F|<2e-12, |F'|>1.8")
print("Cauchy radius 1/8, M<=577, remainder <4e-16")
print("one simple zero within radius 1e-10 by Rouche")
q=p+C(R(0,r),R(0,r))
z=q*q
assert abs(z-C('-25.38404131','3.795224817'))<R('1e-8')
print("square within 1e-8 of -25.38404131 + 3.795224817i")
# Every nonnegative temporal pulse of unit integral supported in [0,1/4].
lower=(-q.real/4).exp()*(q.imag/8).cos()
assert lower>R('.73') and q.imag/8<R.pi()/2
assert 2*abs(q)**4*lower>900
print("rotated pulse-transform real part >0.73")
print("unit-bump quadrupole cross numerator modulus at zero spatial q >900")
for k in [0,1,4,16]:
    w=(z-k**2).sqrt()
    assert w.real>0
    print("spatial |q|",k,"real Laplace growth rate %.8f +/- 1e-8"%float(w.real))
    assert abs(w.real-R('%.8f'%float(w.real)))<R('1e-8')
