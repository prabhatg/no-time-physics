from flint import arb as A, ctx
from scipy.integrate import quad
from math import cos
import z3 as z
from fractions import Fraction as F
ctx.prec=180
def fmt(*values):return ' '.join('%.10g'%float(q) for q in values)
def test(name,*conditions,sat=False):
    s=z.Solver()
    s.add(*conditions)
    ans=s.check()
    print(name,ans)
    assert ans==(z.sat if sat else z.unsat)
    if sat:
        m=s.model()
        print(' '.join('%s=%s'%(x,m[x]) for x in sorted(m,key=str)))
b,c,m,d,e,r,h=z.Reals('a dscale dust d e r h')
test('all-scale pressure lock',b>1,d>0,r==3*d,3*d*b**4==r)
test('no dust creation',b>1,d>0,m==18*d*b-4*d,m==14*d*b)
test('fixed fractional binding budget .2 at a=16',d>0,m==18*d*16-4*d,m-14*d*16<=18*d*16/5)
test('local density matching',m+e+r==0,r==3*e,m!=-4*e)
test('comoving free radiation with gradient',r>0,h!=0,b==0,4*r*b==h)
# 11.36% detected sign excess, label dependent efficiencies can fit exactly
test('selection counterexample',0<=e,e<=1,0<=r,r<=1,
     (e+r)/2==z.Q(4,5),(e-r)/2==z.Q(1136,10000),sat=True)
# angular polynomial nulls and its range via z3
p4=(35*b**4-30*b**2+3)/8
test('negative distribution',b>=-1,b<=1,e>=-1,e<=1,5+4*e*p4<1)
for n in [0,1,2,3,4]:
    def moment(i):return F(0) if i%2 else F(1,i+1)
    v=(35*moment(n+4)-30*moment(n+2)+3*moment(n))/8
    print('mu-power, P4 moment',n,v)
    assert (v==0)==(n<4)
y=A('.7210138631')
M=y*(1/A('.685')-1)
D=9*M/16
d=M/32
X=y+7*M/32
print('D d X',fmt(D,d,X))
print('a, fractional density split, pressure split, comoving refill / D')
for raw in ['1','1.01','1.1','1.5','2','4']:
    a=A(raw)
    density=d*(a-1)**2*(a*a+2*a+3)/a**4
    pressure=-d*(1-1/a**4)
    print(raw,fmt(density/(D/a**3+X),pressure,4*d*(1-1/a)/D))
print('infinity',fmt(d/X,-d,4*d/D))
def j4(t):
    return (105/t**5-45/t**3+1/t)*t.sin()-(105/t**4-10/t**2)*t.cos()
def P(x):return (35*x**4-30*x*x+3)/8
C=A('.8')
print('z/pi, rel density shift, longitudinal and transverse pressure shift / bath density')
for raw in ['0','.5','1','2','4']:
    t=A.pi()*A(raw)
    f=0 if raw=='0' else j4(t)
    def integrate(n):
        return quad(lambda x:C0*cos(float(t)*x)*x**n*P(x),0,1,epsabs=1e-14)[0]
    C0=.8
    rho,p=integrate(0),integrate(2)
    assert abs(C*f-rho)<A('1e-12')
    print(raw,fmt(C*f,p,(rho-p)/2))
# Conservative absolute phase-error allowance using |j4'|<=1/2.
w=A.pi()/6
eta=A('.8')
alpha=C*w.sin()/w
peak=alpha*j4(A.pi()*2)
gap=eta*alpha*(j4(A.pi()*2)-A('.005'))
assert gap>A('.1')
n=4096
err=(-n*gap*gap/8).exp()
assert err<A('.05')
print('peak, detected peak, robust lower gap, threshold, error upper',fmt(peak,eta*peak,gap,gap/2,err))
info=eta*(peak/C)**2/(1-peak**2)
print('per launch Fisher information on modulation',fmt(info))
# Poisson calibrated dust particle counts, comoving number at a=1 vs a=2.
R=A(8)/7
N=A(4096)
thr=(1+R)/2
def rate(x,y):return x*(x/y).log()-x+y
print('dust number ratio, threshold, upper errors baseline vs exchange',fmt(R,thr,(-N*rate(thr,A(1))).exp(),(-N*rate(thr,R)).exp()))
# Equal-wing overlap law. C squared chord in units of U, j normalized overlap.
def jpred(C):
    z=2/(2+C+(C*C+4*C).sqrt())
    return z*z*(1+2*(1-z)/(1+z))
def inverse(j,upper):
    lo,hi=A('.1'),A(2)
    assert jpred(lo)>j and jpred(hi)<j
    for i in range(70):
        m=(lo+hi)/2
        if jpred(m)>j:lo=m
        elif jpred(m)<j:hi=m
        else:raise RuntimeError('interval inconclusive')
    return hi if upper else lo
j=jpred(A(1))
assert j>A('.25')
print('reference log count, duration numerator relative error, chord relative error, phase error, passes')
for exponent in [6,9,12]:
    eps=(12*A(320).log()/10**exponent).sqrt()
    A1=(1-eps).sqrt()
    A2=(1+eps).sqrt()
    l=(A1*inverse(j*(1+eps)/(1-eps),False)).sqrt()
    h=(A2*inverse(j*(1-eps)/(1+eps),True)).sqrt()
    err=2*A.pi()*max(1-A1.sqrt()/h,A2.sqrt()/l-1)
    print(exponent,fmt(max(1-A1.sqrt(),A2.sqrt()-1),max(1-l,h-1),err),err<A('.01'))
assert err<A('.01')
