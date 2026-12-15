from flint import ctx,arb,acb
for bits in [160,240]:
    ctx.prec=bits
    a=arb.pi()/24
    s=acb(arb("0.3755983314413"),arb("5.052238653973"))
    r=arb("1e-11")
    F=acb(-1)
    deriv=acb(0)
    bound=arb(0)
    for j in range(100):
        x=1+arb(j)/2
        Q=(1-2*x)*(1-x)*(1-2*x/3)
        Qp=-arb(11)/3+8*x-4*x*x
        C=2*arb.pi()*x.gamma()/a**x/4/(arb(j+1).gamma()*arb(j+2).gamma())
        D=(Qp+Q*(x.digamma()-a.log()))/4-Q*(arb(j+1).digamma()+arb(j+2).digamma())/2
        V=Q*(s/2).log()+D
        F+=C*(s/2)**(2*j)*V
        deriv+=C*(s/2)**(2*j)*(2*j*V+Q)/s
        n=2*j
        bound+=C*((abs(s)+r)/2)**n*(abs(n*(n-1))*(3*abs(Q)+abs(D))+abs(2*n-1)*abs(Q))/16
    N=100
    E=arb(10000)*N**4*8**51*arb(51).gamma()*9**N/(arb(101).gamma()*arb(102).gamma())
    print(bits, "tail",E.str(7),"residual",abs(F).str(7),"slope",abs(deriv).str(7),"second",bound.str(7))
    assert 4<abs(s)-r and abs(s)+r<6 and s.real>r
    assert abs(F)+2*E<arb('1e-9')
    assert abs(F)+2*E+bound*r*r/2 < r*abs(deriv)
