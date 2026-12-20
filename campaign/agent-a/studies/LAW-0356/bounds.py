"""Outward Arb enclosures for the relaxed gauge fraction at the four stationary points."""
from flint import arb,ctx
ctx.prec=192
Q=arb
pi=Q.pi()
q=Q(-1).exp()/2
p0=Q(781)/840-pi/30
for name,L,x0,a0 in [
    ('absent',None,'.002782147423','1.56436715'),
    ('zero',Q(0),'.002764202315','1.557908022'),
    ('unit',Q(1),'.001146772278','1.557882946'),
    ('tuned',Q(29)/21/p0,'.00005972185864','1.557877918')]:
    X=Q(x0,'0.00000015');A=Q(a0,'0.00000015')
    def at(x,a):
        R=(4*x).exp()
        assert 1<R and R<Q('1.02')
        p=Q(1);r=Q(0);s=Q(0)
        for n,c in enumerate([4*pi,-6*pi,Q(8),Q(-1)],3):
            u=2*c*R**n/(n*(n+1)*(n+2))
            p-=u;r-=4*n*u;s-=16*n*n*u
        # Bound the omitted cap mass in the polynomial continuation.
        v=R-1
        err=Q(0,1)*2*pi*R*v**3
        p=q*(p+err*v*v);r=q*(r+8*err*v);s=q*(s+32*err)
        l=Q(0) if L is None else L
        z=Q(0) if L is None else 2*q*p0/47*(l*x).exp()
        d=47-2*a.cos();G=(d/45).log();j=2*a.sin()/d
        B=(a-pi/2).cos()
        f=4*x+r*G+l*z*(1-a.cos())
        g=p*j+z*a.sin()+(a-pi/2).sin()
        H=4+s*G+l*l*z*(1-a.cos())
        U=r*j+l*z*a.sin()
        V=p*(2*a.cos()/d-j*j)+z*a.cos()+B
        return f,g,H,U,V,B,l,z
    for sign in [-1,1]:
        assert sign*at(Q(x0)+sign*Q('0.00000015'),A)[0]>0
        assert sign*at(X,Q(a0)+sign*Q('0.00000015'))[1]>0
    f,g,H,U,V,B,l,z=at(X,A)
    det=H*V-U**2
    assert H>0 and det>0
    dx=-B*U/det;da=B*H/det
    support=4*dx
    gauge=l*z*(l*dx*(1-A.cos())+da*A.sin())
    frac=gauge/(support+gauge)
    print(name,'gauge share',frac.str(7),'elastic share',(1-frac).str(7))
    if name=='unit':assert Q('.591')<frac and frac<Q('.593')
