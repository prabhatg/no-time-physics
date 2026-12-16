"""Interval bounds for the unreflected Poisson model and Brownian comparator."""
from flint import arb as A, ctx
import z3 as z
ctx.prec=256
def show(*args):
    print(*(x.str(10) if isinstance(x,A) else x for x in args))
def Phi(x):return (1+(x/A(2).sqrt()).erf())/2
u,v,m,b,c,H,a,r=z.Reals('u v m b c H a r')
def cert(name,*pred):
    s=z.SolverFor('QF_NRA')
    s.add(*pred)
    assert s.check()==z.unsat
    print(name,'unsat')
cert('exchange cancels',u==-3*H*m-v,H>=0,m>=0,u+v>0)
cert('Raychaudhuri',H>0,c>0,2*c*H*a==-3*H*m,2*c*a!=-3*m)
cert('barrier violation',u>0,m>=0,u*(m+v)<=c*u,u*v>=c*u,u*(m+v)<c*u)
cert('strict crossing',u>0,m>=0,u*(m+v)<=c*u,u*v>c*u)
cert('tilt likelihood',a>0,r>0,m>0,b>0,m<=u,u<=m+b,
     z.Or(-r*u> -r*m,-r*u < -r*(m+b)))
y=A('.7210138631')
C=y/A('.685')
V=A('.1230803430709','4e-14')
N=V/A('1.1776e-61')**4
eps=1/N.sqrt()
assert eps<A('1e-120')
show('N, spacing, y, total, dust',N,eps,y,C,C-y)
delta=A('1e-103')
def gridbound(M):
    h=1/M.sqrt()
    assert (4*10**6+100)*h+20*(-A(49)**2/3).exp()<delta
for fraction in ['1','.85','.5']:
    m=A(fraction)*(C-y); c=y+m
    assert c<2 and c>A('.7')
    # Taylor tails bound the root rho and tilted mean step h without
    # subtracting two almost equal floating point numbers.
    rho=2*c+A(0,'1e-116')
    h=rho+A(0,'1e-116')
    rate=1+A(0,'1e-116')
    eventual=(-rho*(m+eps)).exp()
    upper=(-rho*m).exp()
    show('active fraction, barrier intercept, slope',fraction,m,c)
    for f in ['1.1','1.5','2','4','10']:
        s=A(f)-1
        gridbound(N*s);gridbound(N*s*rate)
        end=Phi(-(m+c*s)/s.sqrt())
        tilt=Phi(((h-c)*s-m)/(s*rate).sqrt())
        raw=end-delta
        bound=eventual*(tilt-delta)
        diff=end+(-2*c*m).exp()*Phi((c*s-m)/s.sqrt())
        assert 0<raw<1 and 0<bound<1 and diff<1
        show('f, original endpoint lower, tilted crossing lower, Brownian hit',f,raw,bound,diff)
        mesh=A(10)**20
        ex=A('1e-8')
        dt=s/mesh
        gridbound(N*dt)
        loss=mesh*(delta+2*(-ex**2/(2*dt)).exp())
        def hit(r):return Phi(-(r+c*s)/s.sqrt())+(-2*r*c).exp()*Phi((c*s-r)/s.sqrt())
        lower=hit(m+ex)-loss
        assert lower>diff-A('1e-6')
        show('  tightened Poisson lower',lower)
        if f=='2':
            assert raw>A('.05') and bound>A('.05')
    show('eventual barrier hit lower, upper',eventual,upper)
# Future-only volume lower bound integrated directly, H0 dt dimensionless.
def floor(t):
    return 4*A.pi()/3*(t-3*(1-(-t).exp())+A('1.5')*(1-(-2*t).exp())-(1-(-3*t).exp())/3)
lo=A(0); hi=A(2)
for _ in range(28):
    mid=(lo+hi)/2
    if floor(mid)>V:hi=mid
    else:
        assert floor(mid)<V
        lo=mid
show('doubling horizon upper in H0 units',hi)
