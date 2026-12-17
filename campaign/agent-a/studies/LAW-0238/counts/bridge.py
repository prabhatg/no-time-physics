from flint import arb as R,ctx
from fractions import Fraction as Fr
from math import comb
import z3 as Z
ctx.prec=180
def arb(x):return R(x.numerator)/x.denominator
def out(*vals):print(*[f'{float(t):.10g}' if isinstance(t,(Fr,R)) else t for t in vals])

# Recompute LAW-0237 endpoint exactly.
p=Fr('0.0086543123993')
c=p/(1-2*p)
b=Fr(99,100)
d=b-1
J=1+2*d-d*d
a=b-J/(2*(1-d))
u=1/b-1
U=3*d+3*d*d-d**3
Uc=3*u-2*u**3
X=2*c*Uc
rho=b*b*X-U
def endpoint(z):
    Dh=(X-6*c*(Uc+(1/z-1-u)*(1-2*u*u)))/2
    return z*b*Dh-(b*b*X+rho-3*(U+(z-b)*J))/2
ref=1-endpoint(Fr(1))/(endpoint(Fr(2))-endpoint(Fr(1)))
assert endpoint(ref)==0 and a>0 and a<b
out('a, ref, ratio, mean ratio',a,ref,a/ref,(a/ref)**4)
def tailprob(r,n,lower):
    # r = expected ratio of core to reference counts
    return sum(comb(n,i)*r**i for i in range(n+1) if (4*i<=n)==lower)/(1+r)**n
err=Fr(101,99)
for n in [20,50,100]:
    for loss in [Fr(1),err]:
        fp=tailprob(1/loss**4,n,True)
        fn=tailprob((a/ref*loss)**4,n,False)
        out('n, gain, FP, FN',n,loss,fp,fn)
        if n==100:assert fp<Fr(1,100) and fn<Fr(1,100)
    r=(a/ref)**4
    pm=[arb(comb(n,i)*r**i/(1+r)**n) for i in range(n+1)]
    keep=sum(pm[1:-1])
    roots=[(R(i)/(n-i)).sqrt().sqrt() for i in range(1,n)]
    avg=sum(t*z for t,z in zip(pm[1:-1],roots))/keep
    var=sum(t*(z-avg)**2 for t,z in zip(pm[1:-1],roots))/keep
    out('n, empty probability, nonlinear conditional mean, std, Fisher[log ratio]',n,1-keep,avg,var.sqrt(),arb(16*n*r/(1+r)**2))
out('event density conversion, ref duration in spacing units, mean core, mean ref at total expectation 200',
    (R(24)/R.pi()*arb(200/(1+r))).sqrt().sqrt(),200*r/(1+r),200/(1+r))
# Panel geometry. Half the visible anchor time is L. Positions in units L.
# Normalized hub radius is relative to full vertical time 2aL.
D=Fr(2,5)
def span(x,y):
    xi=y*D/(2*x)
    w=(Fr(1,4)-xi*xi)**2
    return xi,w
for x,y in [(a,b),(a,Fr(1)),(Fr(1),Fr(1))]:
    xi,w=span(x,y)
    out('a,b, radial fraction, subinterval mean fraction, residual fraction',x,y,xi,w,1-2*w)
    assert xi<Fr(1,2) and w>0
# 3 counts times 3 panels. No independence is used for the union bound.
def enclose(x,y,n):
    xi,w=span(x,y)
    mu=arb(n*(x/a)**4)
    def eps(mean):return (3*R(1800).log()/mean).sqrt()
    v=eps(mu)
    t=eps(mu*arb(w))
    if not t<1:return None
    lo=(arb(w)*(1-t)/(1+v)).sqrt()
    hi=(arb(w)*(1+t)/(1-v)).sqrt()
    radius2lo=((1+lo-hi)/2)**2-hi
    radius2hi=((1+hi-lo)/2)**2-lo
    if not (hi-lo<1 and radius2lo>0):return None
    return ((mu*(1-v)).sqrt().sqrt()*radius2lo.sqrt(),
            (mu*(1+v)).sqrt().sqrt()*radius2hi.sqrt())
for n in (10**4,10**6,10**8,10**10):
    one=enclose(Fr(1),Fr(1),n)
    bounds=[]
    for y in (b,Fr(1)):
        pair=enclose(a,y,n)
        if pair is None or one is None:
            out('vertical core mean,b,unresolved',n,y)
            continue
        bounds.append((pair[0]/one[1],pair[1]/one[0]))
        out('vertical core mean,b,lower,upper',n,y,*bounds[-1])
    out('certified distinct',len(bounds)==2 and bounds[0][1]<bounds[1][0])
# Exact algebra attacks
x,y,h,w,r,t,j,z,k,L,E,G=Z.Reals('x y h w r t j z k L E G')
def test(name,*conds,want=Z.unsat):
    s=Z.SolverFor('QF_NRA')
    s.add(*conds)
    status=s.check()
    print(name,status)
    assert status==want
test('a common rescaling changes a mean',x>0,h>0,h**4*y==x,y*(h*t)**4!=x*t**4)
test('independent arm reconstruction',w==t*t-r*r,j==(1-t)**2-r*r,
     Z.Or((1+w-j)!=2*t,(1+w-j)**2-4*w!=4*r*r))
test('leaf gate change exactly fakes low rate',x==1,y==.5,t==1,h>0,h!=1,(x*h)**4==(y*t)**4,want=Z.sat)
test('location-dependent retention fakes lapse',x==1,y==.5,w>0,w<1,w*x**4==y**4,want=Z.sat)
test('a pure common local scale hides anisotropy',x>0,x<y,z>0,z*x**4==1,z*y**4==1)
test('strict hub chain carries leaf flash',x>0,x<y,L>0,G==L,x*G>=y*L)
test('arm gate can fake a changed length',E>0,E!=1,x==.99,x*E==1,want=Z.sat)
for odds in [1/err**4,(a/ref*err)**4]:
    q=arb(odds/(1+odds))
    z=R(1)/4
    KL=z*(z/q).log()+(1-z)*((1-z)/(1-q)).log()
    out('worst binomial probability, Chernoff n>=100',q,(-100*KL).exp())
    assert (-100*KL).exp()<R('.0001')
out('Poisson abstention for mean>=200',R(-25).exp())
out('leaf speed cap',a/b)
# Joint visibility and time-vs-space ambiguity.
# Scale one arm's physical distance, preserving vertical time.
def altered(x,y,n):
    pair=enclose(x,y,n)
    return pair[0],pair[1]
meas=Fr(1001,1000)
low=Fr(999,1000)
# Interval monotonicity in the tip displacement follows by taking the
# union count envelopes before reconstruction. Shift all 3 arm geometries.
def budget(x,y,n,tight=False):
    mu=arb(n*(x/a)**4)
    def expand(t,mode):
        return t+mode*(3*R(1800).log()*t).sqrt()
    k1=expand(mu,-1)
    k2=expand(mu,+1)
    j1=expand(mu*arb(span(x,y*meas)[1]),-1)
    j2=expand(mu*arb(span(x,y*low)[1]),+1)
    assert j1>10 and k1>10 and span(x,y*meas)[0]<Fr(1,2)
    lo,hi=(j1/k2).sqrt(),(j2/k1).sqrt()
    assert 1+lo>hi and ((1+lo-hi)/2)**2>hi
    if tight:return k1.sqrt().sqrt()*(R(.25)-hi).sqrt(),k2.sqrt().sqrt()*(R(.25)-lo).sqrt()
    return (k1.sqrt().sqrt()*(((1+lo-hi)/2)**2-hi).sqrt(),
            k2.sqrt().sqrt()*(((1+hi-lo)/2)**2-lo).sqrt())
v=budget(Fr(1),Fr(1),10**8)
xx=budget(a,b,10**8)
yy=budget(a,Fr(1),10**8)
out('arm ±0.1% nuisance contrast interval 0.99',xx[0]/v[1],xx[1]/v[0])
out('arm ±0.1% nuisance contrast interval 1',yy[0]/v[1],yy[1]/v[0])
out('resolved after arm uncertainty',xx[1]/v[0]<yy[0]/v[1])
for n in [10**8,10**10]:
    v=budget(Fr(1),Fr(1),n,True)
    xx=budget(a,b,n,True)
    yy=budget(a,Fr(1),n,True)
    out('tight ±0.1% nuisance',n,xx[0]/v[1],xx[1]/v[0],yy[0]/v[1],yy[1]/v[0],xx[1]/v[0]<yy[0]/v[1])
