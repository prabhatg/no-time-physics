"""Fixed input algebra and probability enclosures for ever.md."""
from math import comb, factorial
from flint import arb as A, ctx
ctx.prec=240

def emit(tag,*xs):
    print(tag,*(x.str(12) if isinstance(x,A) else x for x in xs))

ln2=A(2).log()
Om=A('.315')
emit('flat dust + constant example H2 max, cone volume ratio lower bound',
     1+7*Om,64*Om**2)
assert 64*Om**2>2 and 1+7*Om<4
for q in (A('.28'),A(1)):
    dmin=(A('.01')/ln2).sqrt()/q
    emit('charge trace ceiling, |d| necessary for a 0.01 upward change',q,dmin)
    for d in (A('1e-6'),A('2.44e-6'),A('.001')):
        g=d*q
        # Endpoints and the vertex of the scalar transfer parabola.
        for x in (A(-2),-g,-g/2,A(0),A(2)):
            assert (-x*x-g*x+(x+g/2)**2-g*g/4).contains(0)
        B=ln2*g*g
        emit('trace ceiling, |d|, total upward cap, missing energy for .01 step',
             q,d,B,A('.01')-B)
        for amp in (A('.7'),A('.01'),A('1e-12')):
            for n in (16,64,256):
                s=amp/A(n).sqrt()
                t=(2/A.pi()).sqrt()*B/s
                raw=sum(comb(n,k)*t**k/factorial(k) for k in range(n+1))/2**n
                asym=(2*(n*t).sqrt()-n*ln2).exp()
                if asym.is_finite():
                    assert raw<asym
                box=((1+(B/(A(2).sqrt()*s)).erf())/2)**n
                if raw < 1:
                    assert raw > A(1)/2**n
                if n==64 and amp>A('.001') and d<A('.00001'):
                    assert raw<A('1e-16')
                emit(' A n simplex upper (clip at 1), individual upper',amp,n,raw,box)
# Compound Poisson characteristic exponents. Each argument is the summed
# test weight on one shell, so equality works for joint characteristic functions.
for r in (A(2),A(100)):
    intensity=A(7)
    for vals in (('.3','.8','1'),('-1','.5','.51'),('0','0','0')):
        a,b,c=map(A,vals)
        weights=(a+b+c,b+c,c)
        cells=list(map(A,('1.1','2.3','.7')))
        old=sum(intensity*vol*(w.cos()-1) for vol,w in zip(cells,weights))
        new=sum(r*intensity*vol*((1-1/r)+w.cos()/r-1)
                for vol,w in zip(cells,weights))
        assert (new-old).contains(0)
        emit('intensity factor, log CF, difference',r,old,new-old)
    variance=r*intensity*(1/r.sqrt())**2
    fourth=r*intensity*(1/r.sqrt())**4
    assert variance.overlaps(intensity) and fourth<intensity
    emit('factor, total intensity, active intensity, nonsilent variance, fourth cumulant',
         r,r*intensity,r*intensity/r,variance,fourth)
# Symmetric source-free homogeneous background and a same-sign local test.
for d in (A('1e-7'), A('1e-6'), A('.001')):
    for a in (A('.5'),A('.8'),A(1)):
        side=Om/(2*a**3)
        assert (d*side-d*side).contains(0)
        assert (2*side+1-Om).overlaps(1-Om+Om/a**3)
    emit('d, equal sign short range force relative to gravity',d,2*d*d)
# Pointwise mismatch after seeing the exact-matching result.
B=ln2*A('2.44e-6')**2
n=64
s=A('.01')/A(n).sqrt()
for e in (A('.0001'),A('.001')):
    bound=((1+((B+2*e)/(s*A(2).sqrt())).erf())/2)**n
    emit('uniform mismatch, joint bound from individual increments',e,bound)
e0=(s*A(2).sqrt()*(2*A('.05')**(A(1)/n)-1).erfinv()-B)/2
emit('mismatch where separate-increment ceiling reaches .05',e0)
