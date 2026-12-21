"""Exact three-cone probabilities and finite-population certification. No random sampling."""
from fractions import Fraction as Q
from flint import ctx,arb
from hashlib import sha256
from pathlib import Path
ctx.prec=192
print("design",sha256(Path('orderplan.md').read_bytes()).hexdigest())
def R(q):
    q=Q(q)
    return arb(q.numerator)/q.denominator
def out(*xs):
    print(*(x.str(12) if isinstance(x,arb) else str(x) for x in xs))
def F(x):
    return (1-x/2)**3*(1+x/2) if x<2 else Q(0)
def H(x): # single slice when x=D/r
    return 1-3*x/4+x**3/16 if x<2 else Q(0)
def inverse(y):
    assert 0<y<1
    l,r=Q(0),Q(2)
    for _ in range(100):
        m=(l+r)/2
        if F(m)>y:l=m
        else:r=m
    assert F(l)>=y>=F(r)
    return l,r
def guard(s,e):
    k=(1+e)/(1-e)
    return inverse(F(s)*k)[0],inverse(F(s)/k)[1]
def cap(p,e,n):
    return 2*(-R(n*p*e**2/(2+2*e/3))).exp()
def simpson(t,d):
    a=Q(59,80)
    pts=[(Q(0),Q(1,6)),(a/2,Q(2,3)),(a,Q(1,6))]
    for j in range(4):
        assert sum(w*u**j for u,w in pts)==a**j/(j+1)
    r=t-a
    return (4*a*sum(w*(t-u)**3*H(d/(t-u)) for u,w in pts)+r**4*F(d/r))/t**4
def rival(t,d,c):
    # time slices at lookback t and c*t and left-over probability after the tips
    s=d/t
    p=t**4/40
    w=(F(s)-H(s/c))/(H(s)-H(s/c))
    a,b=p*w/(t/2)**3,p*(1-w)/(c*t/2)**3
    assert (a+b>1 or (0<a and 0<b))
    assert a*(t/2)**3+b*(c*t/2)**3==p
    assert w*H(s)+(1-w)*H(s/c)==F(s)
    return a+b,w*H(2*s)+(1-w)*H(2*s/c)
n=1600000000
for e in (Q(3,2000),Q(3,4000)):
    size=n if e==Q(3,2000) else 4*n
    out('M, relative count tolerance',size,e)
    k=(1+e)/(1-e)
    l0,r0=guard(Q(1,2),e)
    low=arb(0)
    high=arb(0)
    for t in [Q(1),Q(26,25)]:
        for d in [Q(1,2),Q(21,40)]:
            s=d/t
            p=t**4/40
            y,z=F(s),F(2*s)
            assert y==simpson(t,d)
            assert 1==simpson(t,Q(0))
            assert y==1-s+s**3/4-s**4/16
            assert t+d<2
            for u in (1,y,z):
                high+=cap(p*u,e,size)
                low+=cap(p*u,e,16000)
            l,r=guard(s,e)
            tp=R(t)/R(k).sqrt().sqrt()
            tq=R(t)*R(k).sqrt().sqrt()
            dp,dq=tp*R(l/r0),tq*R(r/l0)
            assert (tq<R('1.02') if t==1 else tp>R('1.02'))
            assert (dq<R('1.025') if d==Q(1,2) else dp>R('1.025'))
            err=max(F(2*l)-z/k,k*z-F(2*r))
            assert err<Q(1,100)
            var=2*p*(1-z)
            mass,bad=rival(t,d,s/3)
            assert mass>1
            mass2,good=rival(t,d,Q(2,5))
            assert mass2<1 and good/k-F(2*l)>Q(1,100)
            bs=simpson(t,2*d)
            sep=F(2*r)-k*bs
            high+=cap(p*bs,e,size)+cap(p*good,e,size)+2*(cap(p,e,size)+cap(p*y,e,size))
            if size>n:assert sep>err
            out('T D p F1 F2',t,d,p,R(y),R(z))
            out('observed T ratio lower upper, D ratio lower upper',tp,tq,dp,dq)
            out('AC max forecast vs observed error, variance and fourth cumulant per cell',R(err),R(var),R(var-3*var**2))
            out('D/3 mass FAIL, .4T mass and AC fraction, minimum residual',R(mass),R(mass2),R(good),R(good/k-F(2*l)))
            out('common Simpson AC fraction, shift, minimum residual',R(bs),R(bs-z),R(sep))
            td,dd=t-1,2*d-1
            a,b=6*td-2*dd,3*dd-6*td
            assert 1+a/2+b/3==t and 1+a+b==2*d and 1-dd/3>0
            out('conformal rival time multiplier, width multiplier',1+a/2+b/3,1+a+b)
    out('primary and AC rival aggregate tail bound, sparse uncapped primary sum',high,low)
    assert high<R('.01') and low>1
