from flint import arb,acb,ctx
ctx.prec=164
pi=arb.pi();a=pi/24;mu=arb(6).sqrt()/4
def W(v):return (-v).exp()*(1-9*v+8*v*v-4*v**3/3)
def K(L,j):
    L=arb(L)
    def f(y,an):
        if an and not (y.real>0 and y.real<L*L):return acb("nan")
        r=(L*L-y).sqrt()
        t=(L+r).log()-y.log()/2
        b=[(L*r-y*t)/2,r**3/3,(L*r*(2*L*L-y)-y**2*t)/8,
           (L*r*(2*L*L-5*y)+3*y**2*t)/8][j]
        return b*W(a*y*y)
    delta=arb("1e-30")
    v=acb.integral(f,delta,24,rel_tol=1e-25,abs_tol=1e-25,deg_limit=140)
    # |inner| <= L^4. |W| <= 2 near zero and <= 10 exp(-v) v^3 at v>=24*pi.
    A=576*a
    error=L**4*(2*delta+10*(-A).exp()*(A**3+3*A**2+6*A+6)/(48*a))
    assert v.imag.contains(0)
    return 2*pi*(v.real+arb(0,error))
print("depth D0 D1 Dtime Dspace, enclosures narrower than 2e-9")
for L in [8,16,32,64,128]:
    A,B,C,D=[K(L,j) for j in range(4)]
    z=[(1-A)/mu,B/mu,-C/(2*mu),D/(6*mu)]
    assert all(x.rad()<1e-9 for x in z)
    print(L,*('%.10f'%float(x) for x in z))
print("m/H, birth coefficient bounds valid for any future length")
for m in [arb(".1"),arb(".3")]:
    alpha=4*pi/(3*(arb(6).sqrt()/m)**4)
    F=lambda n:1-(-arb(n)).exp()
    P=alpha*(30-3*F(30)+3*F(60)/2-F(90)/3)
    assert 30*alpha<arb(".03")
    print("%.1f %.10f %.10f"%(float(m),float(1-P)-1e-10,float(1-P*W(30*alpha))+1e-10))
