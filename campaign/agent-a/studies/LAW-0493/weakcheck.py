"""Neutral B conditional checks, deterministic, Python standard library only."""
from math import pi,sqrt,hypot,exp,erfc,factorial
from cmath import exp as cexp
from statistics import NormalDist

# States are empty, already paid and pending. Complex transport on one contact.
def update(q):
    e,f,p=q
    return (f+1j*p,1j*e/2,e/2)

def direct(j,r,kind):
    q=[int(j==k) for k in range(3)]
    z=0j
    h=(1/(1+r) if kind=='stop' else exp(-r))
    for n in range(300):
        z+=h*sum(q)
        q=update(q)
        h*=r/(1+r) if kind=='stop' else r/(n+1)
    assert h<1e-14
    return z

def stopped(r):
    p=r/(1+r)
    e=(1-p)*(1+p*(1+1j)/2)/(1-1j*p*p)
    f=1-p+p*e
    w=1-p+1j*p*e
    return e,f,w,(2*e+f+w)/4

c=1/sqrt(2)
u=c*(1+1j)
a,b=(1+c)/2,(1-c)/2
def fixed(s):
    l=a*cexp((u-1)*s)
    m=b*cexp((-u-1)*s)
    g=(l-m-c*exp(-s))/u
    return (l+m,exp(-s)+g,exp(-s)+1j*g)

err=0
for j in range(3):
    for r in (.01,.3,1,2,3,7):
        err=max(err,abs(stopped(r)[j]-direct(j,r,'stop')))
    for k in range(50):
        s=k*.2
        err=max(err,abs(fixed(s)[j]-direct(j,s,'hold')))
assert err<1e-12
print('18 stopping and 150 fixed checks pass at 1e-12')

tau,omega=1.499,.516
x=tau*omega
def sigma(rho=0):
    return sqrt(omega**2*(.013**2+.008**2)+tau**2*(.008**2+.005**2)
                +2*x*(-.29*.013*.008+rho*.008*.005))
print('x %.6f sigma %.8f [%.8f, %.8f]'%(x,sigma(),sigma(-1),sigma(1)))
def fresh(v,coef=4/pi,j=0): return (1-abs(stopped(v*coef)[j])**2)/2
def smooth(v): return v*v/(2*(1+v*v))
def deriv(f,v=x,d=.00001):
    y=(f(v+d)-f(v-d))/(2*d)
    assert abs(y-(f(v+d/2)-f(v-d/2))/d)<1e-8
    return y

CLEO=.198
sy=hypot(.013,.014)
normal=NormalDist()
cut=normal.inv_cdf(1-.0125/2)
print('comparison chi, propagated sd, z, p two sided, power against smooth')
for name,func in [('smooth',smooth),('fresh',fresh),
                  ('paid',lambda v:fresh(v,j=1)),('pending',lambda v:fresh(v,j=2)),
                  ('stationary',lambda v:fresh(v,j=3)),
                  ('slow pole fresh',lambda v:fresh(v,sqrt(2))),
                  ('slow pole paid',lambda v:fresh(v,sqrt(2),1)),
                  ('initial slope fresh',lambda v:fresh(v,2))]:
    m=func(x)
    sd=hypot(sy,deriv(func)*sigma())
    z=(CLEO-m)/sd
    # Forecast spread of observation minus candidate(xhat), true x fixed.
    shift=(smooth(x)-m)/sd
    power=normal.cdf(-cut-shift)+normal.cdf(shift-cut)
    print('%18s %.8f %.8f %+.5f %.6g %.7f'%(name,m,sd,z,erfc(abs(z)/sqrt(2)),power))
for rho in (-1,0,1):
    z=(CLEO-fresh(x))/hypot(sy,deriv(fresh)*sigma(rho))
    print('rho %d z %.6f log LR smooth/fresh (profile)'%(rho,z),
          '%.6f'%(.5*(z*z-((CLEO-smooth(x))/hypot(sy,deriv(smooth)*sigma(rho)))**2)))
def ratio(v): return fresh(v)/(1-fresh(v))
for name,y,s in [('ARGUS 1992',.206,.070),('ARGUS 1994',.194,hypot(.062,.054))]:
    print('%s direct ratio %.6f prediction %.7f z %.6f'%(name,y,ratio(x),(y-ratio(x))/hypot(s,deriv(ratio)*sigma())))
print('Belle II 2021 delta observed minus predicted (no independence)', '%.8f'%(.187-fresh(x)))
e,f,w,_=stopped(4*x/pi)
lo,hi=0,1
for k in range(60):
    t=(lo+hi)/2
    if (1-abs(e+t*(f-e))**2)/2>CLEO: lo=t
    else: hi=t
print('independent paid probability for CLEO central value %.8f'%hi)
print('calibration multiplier to fit fresh')
lo,hi=0,1
for k in range(60):
    mid=(lo+hi)/2
    if fresh(mid*x)<CLEO: lo=mid
    else: hi=mid
print('%.8f'%hi)

s=2.2
upper=a*exp((c-1)*s)+b*exp((-c-1)*s)+c*exp(-s)
lower=(2+s)*exp(-s)-1
tail=lambda n: exp(s)-sum(s**k/factorial(k) for k in range(n))
assert tail(5)<s*s/4 and tail(4)<s
assert upper<.535 and lower>-.535
print('early Re >= %.9f late norm <= %.9f tails 5,4 %.9f %.9f'%(lower,upper,tail(5),tail(4)))
for m,sd in [(-.961,.077),(-.974,.080)]:
    top=m+normal.inv_cdf(1-.0125/11)*sd
    print('Belle %.3f Bonferroni upper %.6f residual %.6f'%(m,top,(-.535-top)))
