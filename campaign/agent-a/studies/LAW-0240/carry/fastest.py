"""Synthetic conditional tests for fastest-cone and equal-record controls."""
from math import comb
from fractions import Fraction as Q
from flint import arb as F, ctx
import z3 as z
ctx.prec=192
def arb(x):return F(x.numerator)/x.denominator
def out(label,*vals):print(label,*['%.10g'%float(x) for x in vals])
p=Q('0.0086543123993')
c=p/(1-2*p)
b=Q(99,100)
d=b-1
J=1+2*d-d*d
ac=b-J/(2*(1-d))
u=1/b-1
U=3*d+3*d*d-d**3
X=2*c*(3*u-2*u**3)
rho=b*b*X-U
def eq(a):
    lhs=a*b*(X-6*c*(3*u-2*u**3+(1/a-1-u)*(1-2*u*u)))
    return lhs-(b*b*X+rho-3*(U+(a-b)*J))
a=1-eq(Q(1))/(eq(Q(2))-eq(Q(1)))
assert eq(a)==0 and ac<b<a
v=a/b
out('old cold and reference a, speeds',ac,a,ac/b,v)
def tail(r,n,k):
    return sum(comb(n,i)*r**i for i in range(k+1))/(1+r)**n
err=Q(101,99)
for label,r in [('legacy',(ac/a)**4),('fast',1/a**4),('visible',1/v**3),('unit lapse',Q(1))]:
    out(label+' ratio, nominal flag, worst flag range',r,tail(r,100,25),tail(r*err**4,100,25),tail(r/err**4,100,25))
    # Most powerful simple count test at equal priors, exact gates.
    overlap=sum(comb(100,i)*min(r**i/(1+r)**100,Q(1,2**100)) for i in range(101))
    out(label+' optimal average classification error',overlap/2)
# Recompute three-diamond spatial fraction. Arm=.4L, anchors span 2L.
def arm(speed):
    xi=1/(5*speed)
    w=(Q(1,4)-xi**2)**2
    assert (Q(1,4)-xi**2)>0
    return xi,w
for label,speed in [('cold',Q(1)),('reference',v)]:
    out(label+' xi, fraction',*arm(speed))
# Bounds on arm versus a unit anchor panel, including independent 0.1% arm error.
def bounds(mu,vel):
    t=arb(mu)
    def shift(x,s):return x+s*(3*F(1800).log()*x).sqrt()
    x,y=shift(t,-1),shift(t,1)
    j=shift(t*arb(arm(vel/Q('1.001'))[1]),-1)
    k=shift(t*arb(arm(vel/Q('.999'))[1]),1)
    lo,hi=(j/y).sqrt(),(k/x).sqrt()
    assert hi-lo<1 and hi<F('.25')
    return x.sqrt().sqrt()*(F('.25')-hi).sqrt(),y.sqrt().sqrt()*(F('.25')-lo).sqrt()
for n in [10**6,10**8,10**10]:
    l,h=bounds(Q(n),Q(1))
    r,s=bounds(n*a**4,v)
    out('own metric n, cold/unit and reference/unit',n,l/h,h/l,r/h,s/l)
    if n==10**10:assert s/l<l/h
# Multiplicative hidden common exposure cancels inside a fixed patch.
def flash(vel,dt,dx,dt0):
    return (max(Q(0),dt**2-(dx/vel)**2)/dt0**2)**2
low,high=Q('.999'),Q('1.001')
null=flash(Q(1),high,low,low)
alt=flash(v,low,high,high)
out('flash nominal and extremes',flash(v,1,1,Q(1)),null,alt)
for n,k in [(100,1),(10000,5)]:
    # Arb avoids subtracting huge exact integers near unity.
    def cumulative(r):
        x=arb(r)
        return sum(comb(n,i)*x**i for i in range(k))/(1+x)**n
    fp,fn=1-cumulative(null),cumulative(alt)
    out('n, threshold, worst FP FN',n,k,fp,fn)
    if n==10000:assert fp<F('.00001') and fn<F('.00001')
# Event interval implied by the repair in units of an independently calibrated line frequency.
M=Q('2.435e27')
for m0 in ['.0063','.0134','.020']:
    m=Q(m0)
    K=3*M*M*m*m/8
    out('m/eV, K/eV^4, K^(-1/4) eV, rest-diamond mean at 1 eV^-1',m,K,(1/arb(K)).sqrt().sqrt(),F.pi()*arb(K)/24)
def test(label,*args,want=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.add(*args)
    print(label,s.check())
    assert s.check()==want
x,y,b,a,r,k,n,t,h,v,w=z.Reals('x y b a r k n t h v w')
test('two metric speed bound',a>0,b>0,v>=1,b*v>=a,z.Or(b*x<=a,x<=1),x>v)
test('clock pullback density',a>0,b>0,v*b==a,a*b**3*v**3!=a**4)
test('cold arm is blind',a>0,b>a,x>=1,x*b>=a,z.Or(x==1,x*b==a),x!=1)
# Open unit balls x²+16y²<1 and 16x²+y²<1. Average of two allowed velocities.
test('nonconvex union',x==z.Q(9,20),y==x,4*x*x<1,4*y*y<1,x*x+16*y*y>1,16*x*x+y*y>1,want=z.sat)
test('retarded local gate',n>0,n<1,k>0,t==n*k,t>0,t<k,want=z.sat)
