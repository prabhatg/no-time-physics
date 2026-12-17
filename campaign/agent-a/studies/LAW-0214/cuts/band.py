from flint import arb as A, acb as C, ctx
ctx.prec=224
pi=A.pi()
B=1/(64*pi*pi.sqrt())
assert 0<B<A('.01')
def pr(k,*v):print(k,*(a.str(14) for a in v))
def integral(T=None,g=None):
 def fn(v,analytic):
    E=1/(1-v*v).sqrt(analytic=analytic)
    raw=v**6*E**6/15
    if T is None:return raw
    return raw*B*2*T*E*(-(T*(E+g))**2).exp()
 y=C.integral(fn,0,A(3).sqrt()/2)
 assert y.imag.contains(0) and y.real>0 and y.real.rel_accuracy_bits()>68
 return y.real
rho=integral()
pr('rho and passive upper ratio',rho,B)
for T in [A(1)/2,A(1),A(2),A(4)]:
 r=[integral(T,g)/rho for g in [0,1,-A(3)/2]]
 assert 0<r[1]<r[0]<B
 pr('T, normalized rates at gap 0,1,-1.5',T,*r)
def spectrum(E):return E**4*(1-E**-2).sqrt()**5/(960*pi*pi)
pr('long resonant rate / rho',2*pi*spectrum(A(3)/2)/rho)
pr('required source power density at E=1 and 2',64*pi*pi,32*pi*pi)
