import csv
from math import sqrt, log, comb
from scipy.stats import binom, norm
from scipy.special import betainc
from scipy.integrate import quad

def rows(f):
    with open(f) as r:
        return list(csv.DictReader(r))

for row in rows("readings.csv"):
    y,s,base = (float(row[k]) for k in ["reading","se","benchmark"])
    x = (y-base)/s
    print(row["channel"], "benchmark residual %.6f"%x)
    if row["local_p"]:
        p=float(row["local_p"])
        print("reported local-null p",p,"reject",p<=.025)
    else:
        print("zero z %.6f GR two-sided p %.6f"%(y/s,2*norm.sf(abs(x))))
        # Marginal sensitivity for data y ~ Normal(a * base, s)
        for w in [.1,1]:
            marg = norm.pdf(y,base,sqrt(s*s+(base*w)**2))
            print("fixed GR over a~N(1,%.1f^2) %.6f"%(w,norm.pdf(y,base,s)/marg))
        print("power for 1 percent scale departure %.7f"%(
            norm.sf(norm.ppf(.975)-abs(.01*base/s))+norm.cdf(-norm.ppf(.975)-abs(.01*base/s))))
n=k=0
for state in ["plus","minus"]:
    sub=wins=0
    S=var=0
    for r in rows("munich.csv"):
        if r["state"]!=state:
            continue
        a,b,c,d,sign = (int(r[i]) for i in "uu ud du dd sign".split())
        t=a+b+c+d
        w=a+d if sign==1 else b+c
        v=2*w/t-1
        S+=v
        var+=(1-v*v)/t
        wins+=w
        sub+=t
    print(state,sub,wins,"S %.6f se %.6f"%(S,sqrt(var)))
    n+=sub
    k+=wins
assert (k,n)==(7775,10000)
print("event winning score %.6f ideal uniform local p %.6g"%(8*k/n-4,binom.sf(k-1,n,.75)))
# Sensitivity with a conditional per-trial win bound. Under independent
# settings with marginal bias <= tau, TV from uniform <= tau+tau^2.
def ceiling(m):
    v=m/(m+2)
    b=(1-v*(m-1)/(m+3))/3
    return max(2.,2*(sqrt(2)*v*sqrt(v*v+4*b*b)+b*b))

for tau in [0,.001,.005]:
    print("conditional setting bias at most",tau)
    for m in range(7,13):
        p=.5+ceiling(m)/8+tau+tau*tau
        tail=binom.sf(k-1,n,p)
        assert abs(tail-betainc(k,n-k+1,p))<1e-9
        crit=int(binom.ppf(.975,n,p))+1
        power=binom.sf(crit-1,n,.775)
        print("M %d cap %.8f tail %.6g crit %d power.at.775 %.6f"%(m,ceiling(m),tail,crit,power))
# Illustrative IID prior sensitivity for event probability only
for width in [.02,.1]:
    def marginal(bound):
        f=lambda p: binom.pmf(k,n,p)
        return quad(f,bound-width,bound,epsabs=1e-20)[0]/width
    print("iid width %.2f upper .80 vs .75 BF %.5g"%(width,marginal(.80)/marginal(.75)))
# Coherent aligned spin-one, zero population along z measures quadrupole.
# K at fixed M vs rotational heat matched on rank one.
for m in [1,2,4,8,11,12,20,32]:
    v=m/(m+2)
    q=v*(m-1)/(m+3)
    p=(1-q)/3
    p0=(1-v**3)/3
    assert abs(v**3-q-4*m/((m+2)**3*(m+3)))<1e-14
    z=norm.ppf(.975)
    count=((z*sqrt(p0*(1-p0))+norm.ppf(.9)*sqrt(p*(1-p)))/(p-p0))**2
    N=100*int(count/100+2)
    crit=int(binom.ppf(.975,N,p0))+1
    power=binom.sf(crit-1,N,p)
    print("M %d heat %.8f kernel %.8f N %d threshold %d exact power %.6f filter %.8f"%(
        m,p0,p,N,crit,power,comb(2*m,m)/4**m/(m+1)))

# Endpoint discriminator, any untargeted flag is counted explicitly.
for N in range(1,1000):
    k0=int(binom.ppf(.99,N,.05))+1
    power=binom.sf(k0-1,N,.80)
    if power>=.95:
        print("rectangle",N,k0,"alpha %.8f power %.8f"%(binom.sf(k0-1,N,.05),power))
        break
# Signed mixed-trace design. Measure the z component on a z preparation.
# XY sends z to x, XX sends z to -z. Null is the shared model.
N=60
crit=int(binom.ppf(.99,N,.55))+1
print("mixed",N,crit,"alpha %.8f power %.8f"%(binom.sf(crit-1,N,.55),binom.sf(crit-1,N,.90)))
# The effective spreading power in GWTC-3, exploratory mapping only.
print("GWTC-3 exponent, lower, upper",*[round((x-2)/2,3) for x in (3.95,3.88,4.04)])
