"""Four growing modes and a calibrated mirror. No observations."""
from fractions import Fraction as F
from math import pi,sqrt,erfc
from statistics import NormalDist
import z3 as z
Q=lambda x:erfc(x/sqrt(2))/2
b=.04
print('old conditional size, power lower',*['%.8f'%x for x in
 (Q((.33-b)/.1),1-Q((.66399761-.33-b)/.1)-2*Q((.33-b)/.1))])
# Under no axial term, an equal-mean ordinary pickup gives indistinguishable records.
print('mimic pass at zero bias','%.8f'%((1-Q((.664033-.33)/.1))*(1-2*Q(.33/.1))))
sd=.003/8*sqrt(20)
bias=.0001*8
cut=bias+2.576*sd
print('SE, bias, cut, size upper, power at .011 lower, 99 percent detectable',
      *['%.10g'%x for x in [sd,bias,cut,2*Q(2.576),1-Q((.011-cut-bias)/sd),
                              bias+cut+NormalDist().inv_cdf(.99)*sd]])
def G(n):return F(100,100+3*n+2*n*n)
def mix(n):return F(300,500+5*n+n*n)+F(40,100+10*n+15*n*n)
def fit(g):
    p=[1/g(n) for n in range(1,5)]
    u,v,w,last=p
    c=(w-2*v+u)/2
    b=v-u-3*c
    a=u-b-c
    err=last-u+3*v-3*w
    print('P1..4 fit coefficients and difference',*['%.9g'%x for x in p+[a,b,c,err]])
    print('positive fit',min(a,b,c)>0,'power lower %.9g'%(1-Q((abs(err)-cut-bias)/sd) if abs(err)>cut+bias else 0))
    return err
assert fit(G)==0
fit(mix)
# Hidden passive oscillator readouts. Sum r_j x/(x+j), x=n^2.
def prod(xs):
    p=F(1)
    for x in xs:p*=x
    return p
r={j:prod(-j-i*i for i in range(1,5))/prod(k-j for k in range(1,6) if k!=j)
   for j in range(1,6)}
def hide(n):
    x=n*n
    y=sum(r[j]*x/(x+j) for j in r)
    assert y==x*prod(x-k*k for k in range(1,5))/prod(x+j for j in r)
    return y
print('hidden residues',*[str(v) for v in r.values()])
print('hidden addition at modes 1..5',*[str(hide(n)) for n in range(1,6)])
for n in range(1,5):
    cycles=F(664,10**9)*G(n)/(2*pi*n*10000)
    print('mode',n,'phase radians %.9g, SQL spins for one block %.9g'%
          (cycles*2*pi,(1/.003/float(G(n))/(cycles*2*pi))**2))
for ratio in [.1,.5]:
    for f in [1000,10000,1e6]:
        q=2*pi*f/2000
        print('floor ppm %.1f %.0f %.8f'%(ratio,f,1e6*ratio*q*1.054571817e-34*.6377/
                                           sqrt(1000*1.25663706e-6*(1.4106068e-26)**2)))
def check(label,rule,ans=z.unsat):
    s=z.SolverFor('QF_NRA');s.add(rule);assert s.check()==ans
    print(label,ans)
x,y,u,v,a,c,d,t=z.Reals('x y u v a c d t')
P=lambda n:a+c*n+d*n*n
check('third difference',P(4)-3*P(3)+3*P(2)-P(1)!=0)
check('hidden polarization',z.And(x==z.Q(664,1000),y==0,x>.33,z.Abs(y)<.33),z.sat)
check('odd pressure projection',
      ((a+x*u)+(a-x*u)+(a+y*v)+(a-y*v))!=4*a)
check('field residual',z.And(z.Abs(x)<=.0001,z.Abs(y)<=.0001,
          z.Abs(2673*(x+y/10)/4)>.04),z.sat)
check('thermal budget',z.And(z.Abs(x)<=.0001,z.Abs(y)<=.0001,
          z.Abs(160*(x+y/10)/4)>.0044))
check('inverse bias',z.And(*[z.Abs(i)<=.0001 for i in [x,y,u,v]],
                           z.Abs(v-3*u+3*y-x)>.0008))
check('passive two-pole gap', (x*x+u*u)*(y*y+v*v)-(x*y+u*v)**2!=(x*v-y*u)**2)
check('positive root counterexample',z.And(x>0,x<1,y>1,u>0,
                    (1-x)*(y-x)==u*x*y,(1-x)*(1-x/y)<u*x))
check('gyroscopic attack',z.And(a==1,t==z.Q(1,4),a/(1+t)*a/(1+t)<(2/(1+t))**2),z.sat)
# Certify intervals on the crossed products using only signs of rational functions.
V=z.Q(299792458**2,4000**2)
eps=z.Q(1,1000)
W=1+V/(16*(V-1))
B=1/(1+eps*(W-x-V*x/(16*(V-x))))
D=lambda t,r:1/(1+eps*(t*(1-x)-r*x))
for label,p,q,lo,hi,side in [
    ('direct',z.Q(-997000,2003),250,.99995615,.99995616,-1),
    ('crossed',250,z.Q(-997000,2003),.99986901,.99986902,1)]:
    f=1-x+1-B+1-D(600,p)+1-D(12000,q)
    check(label+' bracket',z.Or(z.And(x==lo,f<=0),z.And(x==hi,f>=0)))
    check(label+' product',z.And(x>=lo,x<=hi,side*((1-x)*(1-x/V)-eps*x/16)<=0))
# A strictly proper realization with no direct spin-strain contact.
rr={j:6*(-j)*prod(-j-i*i for i in range(1,5))/prod(k-j for k in range(1,7) if k!=j)
   for j in range(1,7)}
for n in range(0,6):
    x=n*n
    H=sum(rr[j]/(x+j) for j in rr)
    assert H==6*hide(n)/(6+x)
    print('local six-channel addition',n,H)
# Independently check the retarded exponential transfer by convolution.
# Dimensionless oscillator x'' + (2j+n^2)x = 2j drive. At t=0 for truncated exp(nt).
from math import sin,cos,exp
for n in range(1,6):
    t=32/n
    exact=6*float(hide(n))/(6+n*n)
    computed=sum(float(rr[j])/(n*n+j)*(1-exp(-n*t)*(cos(sqrt(2*j+n*n)*t)+n/sqrt(2*j+n*n)*sin(sqrt(2*j+n*n)*t))) for j in rr)
    assert abs(computed-exact)<1e-8
print('32-fold-time check below 1e-8')
