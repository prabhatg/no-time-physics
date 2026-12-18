from flint import arb as R,ctx
ctx.prec=144
def show(*x):print(*(e.str(9) if isinstance(e,R) else str(e) for e in x))
def A(t):
    lo=R(0)
    s=1
    agg=R(0)
    def prim(x):
        return (-(t-x).cosh()*x.cos()+(t-x).sinh()*x.sin())/2
    while lo<t:
        stop=(R.pi()/2 if lo==0 else lo+R.pi())
        hi=stop if stop<t else t
        agg+=s*(prim(hi)-prim(lo))
        lo=hi
        s=-s
    return agg
for time in [1,3,6,10]:
    t=R(time)
    a=A(t)
    mu=1-t.cos()
    B=100*(a/mu)**2
    rival=2*100*(t**4/(24*mu))**2
    show('T,mu,A,C_min,Cbound_continuum_before_rounding',time,mu,a,B,rival)
    assert a>0 and B>0
    if time==10: assert rival<B
    for k in [R(1)/4,R(1),R(4),R(16)]:
        c=(k.sqrt()*t).cosh()-1
        u=(t/k.sqrt()).cosh()
        v=(u-1)/2+(u-(2*t).cos())/(2*(1+4*k))
        assert c*v>a*a
        show('k,C,V,CV/A²',k,c,v,c*v/a**2)
    show('massless gate mean, C_min', t*t/2,100)
