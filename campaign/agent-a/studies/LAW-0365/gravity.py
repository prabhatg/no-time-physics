"""Nominal Newton limit and isentropic closure. Interval arithmetic with Arb."""
from flint import arb as A,ctx
ctx.prec=256
def out(a):
    assert a.is_finite()
    return a.str(14)
gm=A('132712440000000000000')
au=A('149597870700')
c=A('299792458')
for label,g in [('dust',gm),('cancel',A(0)),('signed',-gm)]:
    print(label,'Phi Phi_over_c2 accel at AU',out(-g/au),out(-g/(au*c*c)),out(-g/(au*au)))
def point(x,m,t):
    b=(-x).exp()
    cdf=b
    E=A(0)
    for j in range(1,m):
        b=b*x/j
        cdf+=b
        E+=j*b
    f=E+m*(1-cdf)
    r=x*cdf/f
    u=1-r
    # u=m Pr(K>=m+1)/f
    assert u.overlaps(m*(1-cdf-b*x/m)/f)
    d=-r*(1-r-x*b/cdf)/u
    w=t*u
    cs=w*(1-t*d/(1+w))
    return r,d,w,cs
for m in [1,2,3,4,8]:
    for x in ['.1','1','4','8','12','32']:
        r,d,w,cs=point(A(x),m,A(1)/m)
        assert d>0 and d<m and w>cs and cs>w*w/(1+w) and w<1
        print('boundary m lambda R Dlogu w cs2',m,x,*map(out,[r,d,w,cs]))
for t in [A(-1),A(0),A(1)/4,A(4)/3]:
    r,d,w,cs=point(A(8),4,t)
    print('s w NEC active cs2',*map(out,[-t,w,1+w,1+3*w,cs]))
    # interior at half-radius, mass unit set by gm. Wall outside detector.
    print('interior acceleration at L/2 L=AU no wall inside',out(-gm*(1+3*w)/(2*au**2)))
for t in [A(1)/4,A(4)/3]:
    for n in [1,2,10]:
        l0=A(8)
        lam=l0*A(n)**(-t)
        def capped(x):
            return 4-(-x).exp()*(4+3*x+x*x+x**3/6)
        print('t n/n0 energy ratio',out(t),n,out(n*capped(lam)/lam*l0/capped(l0)))
