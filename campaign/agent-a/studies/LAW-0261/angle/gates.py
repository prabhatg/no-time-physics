from flint import arb as A,ctx
import z3 as z
for prec in (160,256):
    ctx.prec=prec
    def delay(x,a):
        d=v=A(1)
        for j in range(1,101):
            d*=A(5)*x*x/(12*j*(2*j-1+a))
            v+=d
        return 1/v
    a=A(1)+1/A('5.5')
    d=delay(20,a)
    e=delay(100,a)
    b=1/A(100).cosh()
    t=(A(31)*A('2.1e-9')/969).sqrt()/A('2.15e-6')
    co=A(1)/12
    f=(A('.938272')*A('2.435e18')).sqrt()
    h=A.pi()*(A(75)/90).sqrt()/A('2.435e18')
    m=A('.0755')**2/f
    T=(m*A('.15')**4/(6*h))**(A(1)/6)
    C=m*f**2*6*h*T**2/(2*A.pi()**2/45*75*T**3*A('4.4e-10'))
    coeff=C*4**co*(1+co).gamma()**2/A.pi()
    print('precision delay20 delay100 sufficient100 slope Bessel',prec,*[v.str(12) for v in (d,e,b,t,coeff)])
    assert d<A('2.15e-6') and e<A('1e-37') and b>A('1e-45')
    assert t>A('3.81') and t<A('3.813')
s,w,r,u,c=z.Reals('s w r u c')
def check(name,expected,*args):
    p=z.SolverFor('QF_NRA')
    p.add(*args)
    ans=p.check()
    assert ans==expected
    print(name,ans)
    if ans==z.sat:
        print('s w r',*[p.model().eval(j,model_completion=True) for j in (s,w,r)])
gate=969*(s*w*r)**2<=31*z.RealVal('2.1e-9')
check('slope',z.unsat,s>3.813,w>=1,r>=.00000215,gate)
check('small-angle',z.sat,s==.001221,w==1,r==.00000215,gate)
check('flat-unsuppressed',z.unsat,s>=56,w>=.07,r>=.00000215,gate)
check('flat-damped',z.sat,s==57,w==.01,r==.00000215,gate)
check('flat-higher',z.unsat,1-12*c==0,u>0,u<2,1-3*c*u**2<=0)
check('coherence',z.unsat,w>=1e-29,r>=.00000215,w*r<=1e-37)
check('coherence-suppressed',z.sat,w==1e-45,r==.00000215,w*r<=1e-47)
