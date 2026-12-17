from flint import arb as A,ctx
ctx.prec=128
p=A('.0086543123993')
r=1-2*p
alpha=2*(1+r)/(3*p)
hc=A('1.973269804e-7')
moon=A('3.844e8')
u0=moon*A('4.23e-15')/hc
assert u0>2 and u0<9
assert 9/r.sqrt()<A('9.08')
def f(u):return alpha*(u**2-u-1)*(-u).exp()
for u in [A(2),A('9.08')]:
    print('endpoint u, alpha f',u,f(u))
    assert f(u)>1
print('mass band eV',2*hc/moon,9*hc/moon)
def shape(z):return 3*(z*z.cosh()-z.sinh())/z**3
for radii in [(0,0),(6371000,1737000)]:
    score=A(0)
    strength=A(1)
    for u,beta in [(u0,2/(3*p)),(u0/r.sqrt(),2*r/(3*p))]:
        for rad in radii:
            if rad: beta*=shape(u*rad/moon)
        score+=beta*(u*u-u-1)*(-u).exp()
        strength+=beta*(1+u)*(-u).exp()
    print(radii,'force scale and kappa^2/Omega^2',strength,(1-score)/strength)
    assert (1-score)/strength<A('-.95')
