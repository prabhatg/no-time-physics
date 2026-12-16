"""Certified null-gate challenges. No input files required."""
import z3 as z
from flint import arb as A, acb as C, ctx
ctx.prec=192
def show(*a):
    print(*(v.str(10) if isinstance(v,A) else v for v in a))
def cert(name,*args):
    s=z.SolverFor("QF_NRA")
    s.add(*args)
    r=s.check()
    print(name,r)
    assert r==z.unsat
a,b,c,d,w,v=z.Reals('a b c d w v')
cert('positive spectral weights',a>=0,b>=0,w>=0,w<=1,v>=0,v<=1,
     z.Or(a*w+b*v<0,a*w+b*v>a+b))
cert('spectrum cap additive',a>=0,b>=0,c>=0,d>=0,a<=b,c<=d,a+c>b+d)
cert('audit mixture',w>=0,w<=1,a<=c,b<=1,(1-w)*a+w*b>(1-w)*c+w)
# Smoothed stress in the state |0> - b|2_f>. tau=1, delta=.25.
r=A(1)/4
def I(fun):
    # A real-line analytic formula on this interval, continued locally.
    a=C.integral(lambda t,analytic: (-16*t*t).exp()*fun(t),-4,4,rel_tol=1e-24,abs_tol=1e-26)
    assert a.imag.contains(0) and a.real.rad()<A('1e-21') and a.is_finite()
    # Both integrands bounded by 1 outside. Gaussian tail using t^2>=4|t|.
    return (a.real+A(0,((-A(256)).exp()/32).upper()))/A.pi()
p=I(lambda t:1/(1+t*t)**2)
q=I(lambda t:(1-6*t*t+t**4)/(1+t*t)**4)
inside=(4*r*r*p-2*A(2).sqrt()*r*q)/(1+r*r)
full=2*r*r/(1+r*r)
show('packet |A|^2, Re A^2 gated, mean and full in inverse tau',p,q,inside,full)
assert inside<0 and full>0
compact=(4*r*r-2*A(2).sqrt()*r*(-A(1)/16).exp())/(1+r*r)
show('compact sign upper coefficient',compact)
assert compact<0
theta=A.pi()/6
base=(theta/2).sin()
show('old B=0 cap and honest target',base,A(1)/2)
for n in [1,24,56]:
    alpha=A(n)/24
    # threshold for maximal contrast squared >= 1/4
    th=theta/(A.pi()*(((theta/2).cos()**2*4/3)**(1/alpha)-1)).sqrt()
    show('n, critical delta E',n,th)
    for s in ['.01','.1','1','10','100']:
        x=A(s)
        a=theta/(A.pi().sqrt()*x)
        overlap2=(1+a*a)**(-alpha)
        D=(1-(theta/2).cos()**2*overlap2).sqrt()
        # Independent complex Gamma characteristic.
        f=(-C(0,a*alpha)).exp()*(C(1,-a)**(-alpha))
        assert abs(abs(f)**2-overlap2)<A('1e-46')
        assert D>base and (D>A('.5'))==(x<th)
        show('  delta E, hidden overlap squared, D, reaches target',x,overlap2,D,D>A('.5'))
    assert base<A('.5')
    show('  full line, hidden overlap squared, D, reaches target',A(1),base,False)
pmax=(1-A('.05')**(A(1)/10**6))/A('.8')
safe=(A.pi()/8).sin()
mix=safe+pmax*(1-safe)
need=(A('.5')-safe)/(1-safe)
show('zero flags, bad probability upper, mixture cap, needed bad probability',pmax,mix,need)
assert pmax<need and mix<A('.5')
cert('unseen carriers',d>0,b>=0,c==0,c*d!=c*b)
print('zero audit efficiency leaves the entire failure fraction [0,1]')
# Exploratory lower bound from the conformal flow.
for X,L in [('.01','1.5'),('.1','.8'),('1','.2')]:
    x,l=A(X),A(L)
    assert l*(l*l).exp()<theta/(2*x)
    j=l**3/(36*A.pi()*x)
    show('delta E, work lower /E for 1, 24, 56 channels',x,j,24*j,56*j)
# Expansion of the Schwarzian cost and independent spectral coefficient
a=A(3)*(2*A.pi()).sqrt()/(4*24*A.pi())
b=3*(A.pi()/2).sqrt()/(48*A.pi())
assert (a-b).contains(0)
show('weak-switch coefficient per channel',a)
f=1/A('1.01').sqrt()
d=(1-(theta*f/2).cos()**2*(1+theta**2/(A.pi()*A('.01')**2))**(-A(1)/24)).sqrt()
show('finite visible fraction and stressed discrimination',f,d)
assert d>A('.5')
Q=A('1.5').zeta()/(24*A.pi().sqrt())
margin=((theta/2).cos() - theta.cos())/theta
show('gate penalty multiplier, unprojected margin',Q,margin)
for n in (1,24,56):
    for x in (1,10,100):
        correction=n*Q/x
        show('n, delta E, projected and general lower B/E (clip below at zero)',
             n,x,1-correction,margin-correction)
