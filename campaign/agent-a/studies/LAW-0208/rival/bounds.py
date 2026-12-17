from lp import *
def cert(m,low,nums,with_slope):
    n=m*m
    cutoff=n/(4 if low else 1)
    edge=cutoff/(1+cutoff)
    pol=sum(F(w,10**7)*x**i for i,w in enumerate(nums))
    t=x/(1-x)
    val=t*(1-t/cutoff)
    if not low:val*= (1-F(9,20)*t/n)**2
    H=P*x if with_slope else P
    poly=sp.Poly(sp.cancel((H*val-pol)*(1-x)**(2 if low else 4))*(1 if low else -1),x)
    tail=sp.Poly(pol*(-1 if low else 1),x)
    for f,l,r in [(poly,F(0),edge),(tail,edge,F(1))]:
        assert f.eval(l)>0 and f.eval(r)>0
        assert f.count_roots(l,r)==0
    return sum(ar(F(w,10**7))*v for w,v in zip(nums,mm if with_slope else mom))
if __name__=='__main__':
    m=F(199,100)
    # LP candidates shifted outward by 0.000002 or 0.0001 in constant.
    l=cert(m,True,[-606,619686,-3188544,5951289,-4816339,1434494],True)
    u=cert(m,False,[3189803,81822587,893020236,-2046385301,1068354643],False)
    out("moments bounds",l,u)
    assert l>0
    for m in [F(199,100),F(198,100),F(150,100)]:
        n=ar(m*m);f=2*(ar(m)/2).asin()**2
        assert n>ar('.9')*f
        A0=width_factor(ar(m))*n*f*f
        base=A0*(D[0]*n/4)**2
        two=A0*((D[0]-D[3])*(1+n/4)*n/4)**2
        out("m="+str(m)+" prefactor static and two-wave upper",A0,base,two)
        assert two<ar('.01')
        if m==F(199,100):
            out("slope lower and five-reading upper",A0*l*l,A0*u*u)
