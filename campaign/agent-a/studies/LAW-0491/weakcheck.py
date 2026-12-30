"""Neutral B pair transfer. CLEO and Belle II summaries, then exploratory Belle bins."""
from math import hypot, sqrt, atan, cos, pi, exp, sin, erfc
from cmath import exp as cexp
from statistics import NormalDist

t,dt,st=1.499,.013,.008                 # Belle II ps
m,dm,sm=.516,.008,.005                  # inverse ps
x=m*t
def sx(rho):
    return sqrt((m*dt)**2+(t*dm)**2-2*.29*m*t*dt*dm+
                (m*st)**2+(t*sm)**2+2*rho*m*t*st*sm)
obs=.198                                 # CLEO
sigma=hypot(.013,.014)
N=NormalDist()
zcrit=N.inv_cdf(.975)
def chi(x,a,f):
    b=1+a*x
    return (1-b/((b*b+x*x)*(1+(1-f)*a*x)))/2

def marks(x,a,f):
    # Direct geometric sum over all counts of non-decay marks before each death.
    th=2*atan(a)
    r=x/sin(th)                          # in units of decay weight
    z=cexp(1j*th)
    den=2+(2-f)*r
    q=r*(f+(1-f)*(z+z.conjugate()))/den
    before=sum(2*q**k/den for k in range(600))
    after=sum((r*z/(1+r))**k/(1+r) for k in range(600))
    return (1-(before*after).real)/2

for a in (.1,.25,.5,1):
    for f in (0,.25,.5,.75,1):
        assert abs(chi(x,a,f)-marks(x,a,f))<1e-12
print("20 marked-event sums passed")
def inversion(func,target):
    l,h=0.,1.
    assert func(l)<target<func(h)
    for i in range(60):
        y=(h+l)/2
        if func(y)<target: l=y
        else: h=y
    return h
def error(a,f,rho):
    step=1e-5
    grad=(chi(x+step,a,f)-chi(x-step,a,f))/(2*step)
    return hypot(sigma,sx(rho)*grad)
print("x %.8f, sx at systematic correlations -1,0,1"%x,*["%.8f"%sx(r) for r in (-1,0,1)])
null=chi(x,0,0)
print("CLEO sigma %.8f, smooth %.8f, z(obs-model) %.5f"%(sigma,null,(obs-null)/error(0,0,0)))
for f in (0,1):
    y=chi(x,1,f)
    s=error(1,f,0)
    z=(obs-y)/s
    p=erfc(-z/sqrt(2))/2
    power=N.cdf((y-zcrit*s-null)/error(0,f,0))
    ext=[(obs-y)/error(1,f,r) for r in (-1,1)]
    upper=inversion(lambda a:chi(x,a,f)-zcrit*error(a,f,0),obs)
    xmatch=inversion(lambda u:chi(u,1,f),obs)
    rel=obs*(1-y)/(y*(1-obs))
    print("f %d chi %.8f z %.5f extremes %.5f %.5f p %.5g power %.8f alpha upper %.6f xmatch %.6f efficiency ratio %.6f"%(f,y,z,*ext,p,power,upper,xmatch,rel))

# Belle quant-ph/0702267 Table I. Report every bin. No joint chi square.
edges=[0,.5,1,2,3,4,5,6,7,9,13,20]
values=[1.013,.916,.699,.339,-.136,-.634,-.961,-.974,-.675,.089,.243]
errors=[.028,.022,.038,.056,.075,.084,.077,.080,.109,.193,.435]
def minimum(a):
    return -exp(-a*(pi-atan(a)))/hypot(1,a)
v=minimum(1)
assert abs(v+exp(-3*pi/4)/sqrt(2))<1e-12
print("all f, any x quarter lower %.8f"%v)
zscan=N.inv_cdf(1-.025/len(values))
limit=min(y+zscan*s for y,s in zip(values,errors))
bound=inversion(minimum,limit)
print("11 bins one-sided crit %.7f upper minimum %.8f alpha upper %.8f theta upper rad %.8f"%(zscan,limit,bound,2*atan(bound)))
print("edges [ps] A sigma z-to-quarter-floor smooth-mean")
for L,H,y,s in zip(edges,edges[1:],values,errors):
    w=1/t-1j*m
    pred=((cexp(-w*L)-cexp(-w*H))/w).real/(t*(exp(-L/t)-exp(-H/t)))
    print("%4.1f %4.1f %+.3f %.3f %+.3f %+.5f"%(L,H,y,s,(y-v)/s,pred))
ad=.055/.469
print("exploratory published damping point alpha %.7f minimum %.7f"%(ad,minimum(ad)))
