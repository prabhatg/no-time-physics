from math import pi,sqrt,exp,ceil,sin,erf,expm1
from scipy.integrate import quad
from flint import arb,ctx
ctx.prec=180
def fmt(*xs):return ' '.join('%.10g'%x for x in xs)
for j in [1,2,4,8,12]:
    for alpha in (1,2,3,4):
        q=2.**(-alpha)
        # expected pilot workload for max<j, kappa=1, D0=1.
        pilots=sum(16*4**i*(1-q)*q**i*(2-q**i-q**(i+1)) for i in range(j))
        print('bands alpha mean_pilots_partial mean_abs_a_partial',fmt(j,alpha,pilots,.75*4**(j-1)))
for L,a in [(1.,.001),(1e-15,1e-15)]:
    k=a/L;f=k*k/4
    for D in [1,2]:
        p=f*((1+k)**2-1)/(4*D**2)
        rsd=sqrt(3/(2*p)-1)
        print('L a D/L p RSD n',fmt(L,a,D,p,rsd),ceil(rsd**2*1e6))
    # units L=1. U and ramp second bounds, mL <=1.
    I=f*((1+k)**2-1)/8
    J=f*k*k*(1+k)**2/64
    low=I-J
    assert low>0
    bound=(sqrt(1.5*4*I)+sqrt(3*16*exp(.25)*J))/low
    print('massive uniform ramp upper, lower mean',fmt(bound,2*bound,low))
for H in [.1,.5,1]:
    w=sqrt(2)*H
    f=lambda t:sin(4*pi*t)**2*exp(3*H*t-H)
    bd=quad(lambda t:f(t)*sin(w*(1-t))/w,0,.25)[0]
    direct=quad(lambda t:f(t)*(1-t),0,.25)[0]
    print('H BD conformal rel_diff',fmt(H,bd,direct,direct/bd-1))
for eps in [.1,.01,.001]:
    for d,c in [('past',1/eps),('overlap',1/eps),('chain',pi/(4*eps**2))]:
        power=2 if d=='chain' else 1
        Z=eps*erf(sqrt(c)) if power==2 else -expm1(-c)/c
        print('width arrangement score_rate accepted_volume RSD',eps,d,fmt(c,Z,1/sqrt(1e4*Z)))
for m in ['.000511','.105658','.938272','80.37','125.1','173']:
    mu=arb(m);eta=(mu*arb('1.616255e-35')/3/arb('1.973269804e-16'))**2
    assert eta<arb('0.65632643549')
    for p in [0,6,1000]:
        w=(mu**2+p*p).sqrt()
        assert (w*w-mu*mu-p*p).contains(0)
        print('m p eta pole magnitude',m,p,eta.str(9),w.str(12))
