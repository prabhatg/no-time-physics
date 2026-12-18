from flint import arb as R,ctx
from z3 import Reals,SolverFor
ctx.prec=160
pi=R.pi()
eps=R('.00001')
def lines(k,n,t,c):
    assert t>0 and c>0 and t**2/4+3*c**2<1
    p=(pi/n).sin()**2
    return [k/pi*(t**2/4+v*c**2).sqrt().asin() for v in [0,p,2*p,4*p*(1-p)]]
def show(tag,*nums):
    print(tag,*['%.9f'%float(x) for x in nums])
base=lines(128,16,R('.25'),R('.5'))
show('0 axial diagonal second',*base)
def squares(k,error):
    return [(pi*(v+R(0,error))/k).sin()**2 for v in base]
for k,n in [(160,16),(128,8)]:
    h,a,_,_=squares(k,0)
    t=2*h.sqrt()
    c=(a-h).sqrt()/(pi/n).sin()
    vals=lines(k,n,t,c)
    show('K n mb b/a mT mL stability',k,n,t,c,k*t,n*t/c,t*t/4+3*c*c)
    gaps=[x-y for x,y in zip(vals,base)]
    show('turn gaps',*gaps)
    idx=2 if k==160 else 3
    assert all(abs(x)<R('1e-35') for x in gaps[:idx])
    assert abs(gaps[idx])>2*eps
    if k==160:assert k*t>R('32.03')
    else:assert abs(k*t-32)<R('1e-35') and n*t/c<R('7.85')
# Two predictions could explain one reported record if within 2 eps.
for k in [127,129]:
    h,a,d,w=squares(k,2*eps)
    e=d+h-2*a
    show('K, curvature *1e6 lower/upper',k,(e*10**6).lower(),(e*10**6).upper())
    assert (e < -R('3e-7') if k==127 else e>R('3e-7'))
h,a,d,w=squares(128,2*eps)
p=1-(w-h)/(4*(a-h))
n=pi/p.sqrt().asin()
t=2*h.sqrt()
c=(a-h).sqrt()/(pi/16).sin()
for name,x,center,rad in [('n',n,16,'.008'),('mT',128*t,32,'.00013'),('mL',16*t/c,8,'.00015')]:
    assert abs(x-center)<R(rad)
    print(name,'center and certified radius',center,rad)
def test(tag,status,*args):
    s=SolverFor('QF_NRA');s.add(*args)
    r=str(s.check());print(tag,r);assert r==status
G,F,P,Q,H,A,D,W=Reals('G F P Q H A D W')
common=[P>0,Q>0,P<1,Q<1,G>0,F>0,H>0,H+3*G<1,H+3*F<1,A==H+G*P,A==H+F*Q]
test('geometry twin','sat',*common,P!=Q,D==H+2*G*P,D==H+2*F*Q)
test('geometry split','unsat',*common,P!=Q,W==H+4*G*P*(1-P),W==H+4*F*Q*(1-Q))
test('null harmonic','sat',A==H,P!=Q,G==0,F==0)
test('curvature failure','unsat',*common,D==H+2*G*P,H+D<2*A)
