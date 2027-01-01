"""Independent transfer checks. Analytic moments, table inputs, no fitted H0."""
from math import log, sqrt, exp, hypot, lgamma
from scipy.special import digamma
from scipy.integrate import quad
from statistics import NormalDist

def fmt(*x):
    print(' '.join(f'{y:.8g}' if isinstance(y,float) else str(y) for y in x))

zcrit=NormalDist().inv_cdf(1-.025/128)
def score(pred,ref,error):
    z=(ref-pred)/error
    power=NormalDist().cdf(abs(z)-zcrit)+NormalDist().cdf(-abs(z)-zcrit)
    fmt('model observed sd z logL-vs-saturated normal-design-power',pred,ref,error,z,-z*z/2,power)

for n in [1,2,3,10,100000]:
    k=6*n
    ladder=exp((log(6)-digamma(6)-log(k)+digamma(k))/2)
    sbf=sqrt((1+1/k)/(1+1/6))
    epm=exp(lgamma(k+.5)-lgamma(k)-.5*log(k))
    assert sbf<=1<=ladder+1e-14
    fmt('blocks ladder SBF EPM',n,ladder,sbf,epm)
# Local Distance Network Section 5, O1 and O2
a,da,b,db=73.11,.92,73.45,1.78
g=exp(.5*(log(6)-digamma(6)))
fmt('orthogonal measured ratio',a/b)
for m in [1.,g,g*sqrt(7/6)]:
    fmt('proposed O1/O2 ratio',m)
    score(0.,a-m*b,hypot(da,m*db))
# Ten Type II observations from Vogl et al., Table 1
z=[.01393,.01449,.01523,.01061,.03908,.02811,.01801,.03789,.02077,.03157]
v=[-90,-127,-180,-68,-144,62,-202,-134,256,178]
# DESI DR2 Eq.17 and Cooke et al. Eqs.12 and 14
Om,dOm,p,dp,rho=.2975,.0086,101.54,.73,-.92
for w,s in [(.02166,hypot(.00015,.00011)),(.02235,hypot(.00016,.00033))]:
    h=sqrt(6*w/Om)
    rd=147.05*(w/.02236)**(-.13)*(6*w/.1432)**(-.23)
    fmt('baryons h rd hrd',w,h,rd,h*rd)
    obs=p*sqrt(Om)
    pred=sqrt(6*w)*rd
    dx=.5*obs*dOm/Om
    dy=obs*dp/p
    ds=sqrt(dx**2+dy**2+2*rho*dx*dy)
    theory=.14*pred*s/w
    fmt('obs-sd BBN-sd',ds,theory)
    score(pred,obs,hypot(ds,theory))
    fmt('critical rd fractional accuracy for one obs sd',ds/pred)
    # Equality horizon using 2.7255 K photons and 3.04 massless species.
    c=299792.458
    wr=2.473e-5*(1+.2271*3.04)
    req=c/100*sqrt(wr/2)/(6*w)
    fmt('equality Mpc',req)
    def D(x):
        return c/(100*h)*quad(lambda y:(Om*(1+y)**3+1-Om)**(-.5),0,x)[0]
    for flow in [False,True]:
        lengths=[D((1+x)/(1+u/c)-1 if flow else x) for x,u in zip(z,v)]
        ns=[1+int(d/req) for d in lengths]
        means=[exp(lgamma(k+.5)-lgamma(k)-log(k)/2) for k in (6*n for n in ns)]
        fmt('peculiar correction',flow,'Mpc',*lengths)
        fmt('blocks',*ns)
        fmt('mean EPM ratio, RMS source SD, gain-only SE for mean',
            sum(means)/len(z),sqrt(sum(1-m*m for m in means)/len(z)),sqrt(sum(1-m*m for m in means))/len(z))
    # V13. Diagnostic for same-domain SBF and unbiased masers with equal TRGB transfer.
    dh=.5*h*hypot(dOm/Om,s/w)
    score(h*100,73.434,hypot(100*dh,1.795))
