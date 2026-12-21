"""Local equilibrium and cycle records. All population bounds use Arb."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from itertools import product
from flint import arb as R, ctx
ctx.prec=224
print('plan',sha256(Path(__file__).with_name('causalplan.md').read_bytes()).hexdigest())
N=250_000_000
M=4096
def show(*v):
    print(*(z.str(11) if isinstance(z,R) else z for z in v))
def probs(a,b):
    w=[(-a+b/2).exp(), R(1), (a+b/2).exp()]
    return [v/sum(w) for v in w]
def odds(hist):
    l,m,r=map(R,hist)
    return (r/l).log()/2,(l*r/(m*m)).log()
def finite(p):
    h=[int((v*N).floor().unique_fmpz()) for v in p]
    h[1]+=N-sum(h)
    assert min(h)>0 and sum(h)==N
    return h
def read(h0,h):
    a0,b0=odds(h0)
    a,b=odds(h)
    return a/a0,(b/b0).sqrt(),2*(a+b)
def clock(period,phase):
    # Count reference ticks in a half-open gate over M test cycles.
    stop=phase+period*M
    return Q(stop.numerator//stop.denominator-phase.numerator//phase.denominator,M)
e=R(1)/500
err=((1+e)/(1-e)).log()
ea,eb=err/2,2*err
show('max abs A, B, mean W',ea,eb,2*(ea+eb))
fail=R(0)
small=R(0)
for drift,pt,wd in product([0,1],[0,1],[0,1]):
    f,beta=(R(9)/10,R(11)/10) if drift else (R(1),R(1))
    a0=beta*f*9/10
    b0=beta*f*f/2
    d=R(20+wd)/20
    t=R(25+pt)/25
    a,b=d*a0,t*t*b0
    p0,p=probs(a0,b0),probs(a,b)
    for q in p0+p:
        fail+=2*(-N*q*e*e/3).exp()
        small+=2*(-100000*q*e*e/3).exp()
    h0,h=finite(p0),finite(p)
    show('settings drift period gap',drift,pt,wd,'histograms',h0,h)
    x,y,z=read(h0,h)
    show('gap period work',x,y,z)
    assert abs(x/d-1)<R('.01') and abs(y/t-1)<R('.019')
    assert abs(z-2*(a+b))<R('.03')
    # Outward lower and upper bounds on every histogram in the guard.
    for sign in [-1,1]:
        width=(a+sign*ea)/(a0-sign*ea)
        period=((b+sign*eb)/(b0-sign*eb)).sqrt()
        show('joint edge',sign,width,period)
        assert abs(width/d-1)<R('.01') and abs(period/t-1)<R('.019')
        assert (width>R('1.025') if wd else width<R('1.025'))
        assert (period>R('1.02') if pt else period<R('1.02'))
    ticks=[clock(Q(25+pt,25),Q(i,25)) for i in range(25)]
    print('min max ticks',min(ticks)*M,max(ticks)*M)
    assert max(abs(j/Q(25+pt,25)-1) for j in ticks)<Q(3,10000)
    # Offset witness and transverse alternative.
    delta=R(1)/10
    shifted_gap=d+delta
    assert ((shifted_gap-delta)*a0-a).contains(0)
    c,s=R(4)/5,R(3)/5
    for sign in [-1,1]:
        logw=sign*c*a/c+(c*c+s*s)*b/2
        assert (logw-(sign*a+b/2)).contains(0)
    w=2*(a+b)
    rival=2*(a+c*c*b)
    show('true reversal alternative gap',w,rival,w-rival)
    assert w-rival>R('.32')
    # Exploratory Gaussian sampling budget, 50k events for a separate mean.
    assert 4*b<R('2.17')
assert 2*(ea+eb)<R('.03') and fail<R('.001') and small>1
show('union failure cap all cells',fail)
show('smaller budget uncapped sum',small)
show('clock uniform bound',R(1)/M)
show('exploratory active error >.05, per cell cap',2*(-R(50_000)*R('.05')**2/(2*R('2.17'))).exp())
print('passed')
# Illustrative SI scaling. This does not establish device capabilities.
kBT=R('1.380649e-23')*300
k=R('1e-5')
mass=R('1e-15')
F=(kBT*k/2).sqrt()
L=R('.9')*kBT/F
show('SI rms m, F N, L m, period s, reference work J',(kBT/k).sqrt(),F,L,2*R.pi()*(mass/k).sqrt(),R('2.8')*kBT)
show('all labels at 1k independent pairs/s, days',R(8*N)/(1000*86400))
