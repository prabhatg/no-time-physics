"""Local equal-time covariance, overlap, and Alcock–Paczynski test."""
from fractions import Fraction as Q
from math import isqrt, comb
import z3 as z

def check(name, law, *premises):
    s=z.SolverFor("QF_NRA")
    s.add(*premises,z.Not(law))
    result=s.check()
    print(name,result)
    assert result==z.unsat

d,h,r,t,v,p,w,x,y,q=z.Reals("d h r t v p w x y q")
# r_i = r +/- h/2. Strip pi/(12*d) from the lens volume.
a,b=r+h/2,r-h/2
u=r-d/2
check("lens", (a+b-d)**2*(d*d+2*d*(a+b)-3*(a-b)**2)==
      16*d*u**3+12*(d*d-h*h)*u**2)
check("nested boundary", d*d-h*h==0,z.Or(d==h,d==-h))
# Equal-time overlap A(d)=V(u)+d V'(u)/4, u=eta-d/2
check("strict overlap decrease",-p/2+p/4-d*w/8<0, p>0,w>=0,d>=0)
# Leading variance of standardized difference. Distances are infinitesimal.
check("space-time limit",2*(2*d*d-(d*d-h*h))==2*(d*d+h*h))
check("nested limit",d*d+h*h==2*d*d,h*h==d*d)
check("mixed excess",(2+x*x)**2-4*(1+x*x)==x**4)
check("flat ruler",2*v*x==q*t*y,p*v==t*y,2*x==q*p)
# Orthogonal mixture first-order geometry. g is d/|delta eta|.
# m = (V_mixed/V_rad -1) / (V_transverse/V_rad).
g,m,k=z.Reals("g m k")
check("mixture reconstruction",m*m*(g+1)*g*g==(g-1)**3,
      g*g==1+k*k, m*k*g==(g-1)**2, k>0,g>1)
check("mixture monotonic derivative",3*g*(g+1)-2*(g*g-1)-g*(g-1)==4*g+2)
# Two different metric scales produce identical counts if density is unknown.
check("scale",16*v*(p/16)==v*p)
# Parseval for marked samples (q = local fraction). Count variance v.
check("overlap difference", 2*v-2*v*(1-q+q*x)==2*v*q*(1-x))
check("Bianchi constraint", t==0, t+x==0,x==0)
check("Poisson shot noise",v/(p*p)+v/(p*p)-2*w/(p*p)==2*(v-w)/(p*p),p>0)

def sqrt_bounds(x):
    D=10**38
    n=isqrt(x*D**2//1)
    assert n*n <= x*D**2 < (n+1)**2
    return Q(n,D), Q(n+1,D)

def atan(x):
    a=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(32))
    return a,a+x**65/65
A,B=atan(Q(1,5));C,D=atan(Q(1,239))
pi=(16*A-4*D,16*B-4*C)

def report(name,lo,hi=None,n=10):
    if hi is None: hi=lo
    assert lo<=hi
    print(name,lo*10**n//1,-(-hi*10**n//1),'x 10^-'+str(n))

def beta(n):return Q(6,(n+1)*(n+2)*(n+3)*(n+4))
def share(n,s):return (1-s)**(n+3)*(1+(n+2)*s/2)
# independent shell check integrate (1-r)^n*(r^3-3sr^2/2+s^3/2)
def direct(n,s):
    def J(m):
        return sum((-1)**i*comb(n,i)*(1-s**(m+i+1))/(m+i+1) for i in range(n+1))
    return (J(3)-3*s*J(2)/2+s**3*J(0)/2)/beta(n)
for n in range(9):
    for j in range(17):
        s=Q(j,16)
        assert share(n,s)==direct(n,s)
print('153 direct overlap cross-checks')
# n=4,8 in pure eras, n=4..8 in matter+radiation. s=d/(2*eta).
def score(rows,slo,shi,a,b):
    # H^4 V coefficient without 4 pi/3 is between a and b
    wlo=sum(lo for _,lo,_ in rows)
    whi=sum(hi for _,_,hi in rows)
    lo=sum(x*share(n,shi) for n,x,_ in rows)/whi
    hi=sum(y*share(n,slo) for n,_,y in rows)/wlo
    assert 0<lo<=hi<1
    vmin=4*pi[0]*a/3
    vmax=4*pi[1]*b/3
    smin=1/(3*sqrt_bounds(vmax)[1])
    smax=1/(3*sqrt_bounds(vmin)[0])
    report("s Hubble radius",slo,shi)
    report("correlation",lo,hi)
    report("H^4 V",vmin,vmax)
    report("sigma Omega / gamma",smin,smax)
    l=smin*sqrt_bounds(2*(1-hi))[0]; h=smax*sqrt_bounds(2*(1-lo))[1]
    report("sigma Hubble contrast / gamma",l,h)
    report("q cap at gamma=.01",Q(1,10**6)/(h*h),Q(1,10**6)/(l*l),n=18)
    report("q cap at gamma=1",Q(1,10**10)/(h*h),Q(1,10**10)/(l*l),n=18)
    # If Gaussian, P(|delta|<eps) <= sqrt(2/pi) eps/sigma
    report("one-pair probability upper at gamma=.01, q=1",
           sqrt_bounds(2/pi[0])[1]/(1000*l),n=12)
for power in (1,2):
    print("power",power)
    s=Q(1,2*power)
    n=4*power
    print("exact rho",share(n,s))
    score([(n,Q(1),Q(1))],s,s,power**4*beta(n),power**4*beta(n))
print('dust+radiation at a=1/1100')
a,b=[(k-1)/2 for k in sqrt_bounds(1+Q('.3')/(1100*Q('.00009')))]
rows=[(4+i,comb(4,i)*beta(4+i)*a**i,comb(4,i)*beta(4+i)*b**i) for i in range(5)]
score(rows,(1+b)/(2*(1+2*b)),(1+a)/(2*(1+2*a)),
      (1+2*a)**4*sum(x for _,x,_ in rows)/(1+b)**8,
      (1+2*b)**4*sum(y for _,_,y in rows)/(1+a)**8)
print('conditional angular/radial slope targets, q=1, per radian')
with open('desi.txt') as src:
    for line in src:
        if line.startswith('#'):continue
        name,red,*_,F,e=line.split()
        print(name,red,Q(F)/2,Q(e)/2)
# At F*dtheta/dz=1. G=1 for the comparator.
a,b=sqrt_bounds(Q(2))
report("mixed/radial q=1 k=1",3/(2*b),3/(2*a))
report("excess over transverse q>0 k=1",3/b-2,3/a-2)
print('T619 unlimited normalized mean square L=8',Q(4,3)+Q(62,3*64)-Q(32,512))
