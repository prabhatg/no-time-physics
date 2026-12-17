from flint import arb as A, arb_poly as P, ctx
ctx.prec=192
u=P([0,1]); pi=A.pi()
def show(*args): print(*(x.str(9) if isinstance(x,A) else x for x in args))
# LAW-0223 polynomial quadrature adapted to an arbitrary past tip.
def volume(z,m=32,n=18):
    L=A('.685')
    top=1/(1+z).sqrt()
    def integ(f):
        p=f.integral()
        return p(1)-p(-1)
    b=top/(2*m)
    tip=A(0); val=A(0); err=A(0)
    for i in reversed(range(m)):
        c=(2*i+1)*b
        x=c+b*u
        d=1-L+L*c**6
        r=(L*(x**6-c**6))*(1/d)
        bound=L*((c+b)**6-c**6)/d
        assert bound<1
        p=P([1]);a=A(1);term=p
        for k in range(1,n+1):
            a*=-A(2*k-1)/(2*k)
            term*=r
            p+=a*term
        factor=2/d.sqrt()
        err=err.max(factor*bound**(n+1)/(1-bound))
        G=(factor*p).integral()
        C=tip+b*(G(1)-G)
        val+=b*integ(x**7*C**4)
        tip=C(-1)
    B=2/(1-L).sqrt()+err
    return 8*pi/3*(val+A(0,(B**3*err/2).upper()))
def norm(x):return (1+(x/A(2).sqrt()).erf())/2
def phi(x,v):return (-x*x/(2*v)).exp()/(2*pi*v).sqrt()
V=volume(A(0)); assert abs(V-A('.1230803430709'))<A('4e-14')
a=A(0);b=A(1)
for _ in range(28):
    j=(a+b)/2
    if volume(j)*2>V:a=j
    else:
        assert volume(j)*2<V
        b=j
half=(a+b)/2+A(0,((b-a)/2).upper())
show('z(half)',half)
y=A('.7210138631')
priors=[('Pantheon+',A('-.838'),A('-.62')),('Union3',A('-.667'),A('-1.09')),('DESY5',A('-.752'),A('-.86'))]
earlier={'constant':y,'reverse':-y}
for z in [A('.1'),half,A('.3'),A('.5'),A(1)]:
    f=volume(z)/V if z is not half else A('.5')
    if z is not half:assert f.overlaps(volume(z,64,16)/V)
    s=1/f-1
    sd=s.sqrt()
    def surviving(l,h):
        rise=lambda u:norm((u-y)/sd)-norm((u+y)/sd)
        return rise(h)-rise(l)
    negative=norm(-y/sd)
    survival=1-2*negative
    below=surviving(A(0),y)
    above=survival-below
    assert above>0 and below>0 and above<A('.95') and below<A('.95')
    show('z,f,negative endpoint,cross or hit,alive below w=-1,alive above',z,f,negative,1-survival,below,above)
    for label,w0,wa in priors:
        x=(1+z).log()
        ratio=(3*((1+w0+wa)*x-wa*z/(1+z))).exp()
        mass=surviving(A('.9')*ratio*y,A('1.1')*ratio*y)
        assert 0<mass<A('.5')
        show('  comparator,w(z),w_eff,ratio,alive and matches 10%',label,w0+wa*z/(1+z),ratio.log()/(3*x)-1,ratio,mass)
        if z is half:earlier[label]=ratio*y
for e in [A('.1'),A('.3')]:
    u=e*e
    def pred(x,v,s):
        mu=v*y/(v+u)
        var=u+v*u/(v+u)+s
        return phi(x-mu,var)
    for k,x in earlier.items():
        for a in [1,3,10]:
            b=pred(x,1,1)/pred(x,a*a,0)
            joint=b*phi(y,1+u)/phi(y,a*a+u)
            show('error, record, prior scale, conditional, joint BF',e,k,a,b,joint)
import z3 as Z
a,b,c,d,k=Z.Reals('a b c d k')
def check(name,*args):
    sol=Z.SolverFor('QF_NRA')
    sol.add(*args)
    assert sol.check()==Z.unsat
    print(name,'unsat')
check('nested covariance',a>0,a<=b,b<=1,c*a*b==a,d*b==1,c!=d)
check('energy exchange confounding',a>0,b>0,k==c+3*a*b*(1+d),c+3*a*b*(1+d+1)!=k+3*a*b)
check('posterior predictive variance',a>0,b>0,c*(a+b)==a,d==a*(1-c)**2+b*c**2,d*(a+b)!=a*b)
