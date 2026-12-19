"""Two independent evaluations of the unordered second moment, in m=1 units."""
from flint import arb as A,ctx
from math import pi,sqrt,sin
from scipy.integrate import quad
from scipy.special import j0,i0
ctx.prec=360
def log(*a):print(*(x.str(13) if isinstance(x,A) else format(x,'.12g') if isinstance(x,float) else x for x in a))
def exact(n,t):
    # Series for 1 / (2 sqrt(z(z+4))-alpha), power coefficients in 1/z
    alpha=1/A(n);t=A(t)
    assert alpha<=4 and t<=32
    u=A(0);v=A(0);w=A(1);a=A(1);total=A(0)
    for k in range(250):
        if k:w*=A(6-4*k)/k
        r=w+(alpha/2 if k==1 else 0)-4*v+alpha**2*u/4
        assert abs(r)<2*A(6)**k
        u,v=v,r
        total+=r*a/4
        a*=(t/2)**2/((k+1)**2)
    # r_k bounded by 2*6^k by induction, next term ratios below 1/2.
    assert 6*(t/2)**2/(251**2)<A(1)/2
    total+=A(0,(6**250*a).upper())
    mu=t.bessel_j(0)/2
    var=total-mu**2
    assert var>0 and var.rad()<A('1e-38')
    y=(4+alpha**2/4).sqrt()
    p=alpha/(4*y)
    pole=(y-2).sqrt()
    I=(pole*t).bessel_i(0)
    lo,hi=p/2*(I-1),p/2*(I+1)
    assert lo<var<hi
    return var,pole,p,lo,hi
for n in [.25,1,4,16]:
    for t in [2,4,8,16,32]:
        var,pole,p,lo,hi=exact(n,t)
        a=1/n
        J=quad(lambda x:a*a*j0(2*t*sin(x))/(pi*(a*a+16*sin(2*x)**2)),0,pi/2,
                 epsabs=2e-14,epsrel=2e-13,limit=400)[0]
        num=(float(p)*i0(float(pole)*t)-J)/2
        assert abs(num-float(var))<1e-10*float(var)+1e-12
        log('n t mean variance lambda p low high cut',n,t,j0(t)/2,var,pole,p,lo,hi,num)
for n in [1,2,4,8,16,32,64,128,256,512,1024,10**4,10**8,10**16]:
    r=A(n)
    x=1/(2*r)
    y=(4+x*x).sqrt()
    pole=(y-2).sqrt()
    p=x/(2*y)
    s=1/(4*r)
    assert 2*s>pole
    mass=1/(8*s*r*(1+s*s).sqrt())
    assert mass<A('.5')
    log('density lambda bound-count Abel-denominator',n,pole,x*x.exp()/4,1-mass)
    if n>=4:
        j=r.log()
        for u,t in [('critical',4*r*(j+j.log()/2)),('early',4*r*j),('late',6*r*j)]:
            v=p*(pole*t).bessel_i(0)/2
            log('window',n,u,t,v,p/2)
log('critical limit',1/(16*(2*A.pi()).sqrt()))
