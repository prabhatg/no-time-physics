from math import factorial
from flint import arb as A,acb as C,ctx
ctx.prec=134
def integrate(fn):
    def f(s,analytic):
        if analytic and not s.real>0:return C('nan')
        return (1-s).exp()*fn(s)
    v=C.integral(f,1,80,rel_tol=1e-19,abs_tol=1e-20)
    assert v.imag.contains(0)
    # |observable| < 10 for s>=80 on every test
    return v.real+A(0,10*A(-79).exp())
def out(k,x):
    assert x.rad()<A("1e-10")
    print(k,"%.10f"%float(x))
out("mass",integrate(lambda s:1))
a=integrate(lambda s:1/s)
out("regular G(0)",a)
for z in [A("1e-4"), A(1)/16,A(1)]:
    b=integrate(lambda s:1/(s+z))
    c=integrate(lambda s:1/(s+2*z))
    out("inverse/z",1/(1+z*b))
    out("TT excess",2*z*(b-c))
    out("slow excess",8*z*(b-c)/3)
for r in [1,4,8]:
    out("potential r="+str(r),integrate(lambda s:4*(-r*s.sqrt()).exp()/3))
    out("force r="+str(r),integrate(lambda s:4*(1+r*s.sqrt())*(-r*s.sqrt()).exp()/3))
out("massive TT noise T=0",integrate(lambda s:1/(2*s.sqrt())))
out("massive TT noise T=1",integrate(lambda s:(1+2/(s.sqrt().exp()-1))/(2*s.sqrt())))
d=A('52e-6')/A('5e-19')
log10=((4*(1+d)/3).log()-d)/A(10).log()
assert log10 < -45000000000000
print("52 micron log10 force upper < -45000000000000")
print("geometry: eligible parents, shot variance, count variance, signed skew lower")
for m in [24,48,96]:
    out(str(m)+" shot",A(m)**2/6)
    out(str(m)+" var",A(m)**2*(1+m)/6)
out("skew floor",A(6).sqrt()**3/64)
# Uniform 4D diamond q=tau^2 in units of T^2, Poisson factorial series
def tail(mu,include):
    S=A(0)
    for j in range(32):
        moment=A(12)/((j+1)*(j+2)**2*(j+3))
        b=A(1)
        if include:
            b-=A(2)/mu/(j+2)
            b+=A(1)/mu**2/((j+2)*(j+3))
        S+=(-1)**j*moment*b/(factorial(j)*factorial(j+1))
    return 1-S/6+A(0,'1e-60')
for m in [24,48,96]:
    out("proper pilots",tail(m,False))
    out("included",tail(m,True))
