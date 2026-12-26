"""Clements et al. Fig. 3a. Conditional Gaussian likelihood, exact binomial design."""
import csv
from math import comb, erfc, sqrt, exp, log
from fractions import Fraction as F
from statistics import NormalDist
with open('inputs.csv') as f:
    a,s,tau,st=map(float,next(csv.DictReader(f)).values())
sf=lambda z: erfc(z/sqrt(2))/2
k=NormalDist().inv_cdf(.975)
print("A, SE, fitted lifetime and SE",a,s,tau,st)
print("cap  SE  bias  z  upper tail  log(Lcap/Lbest)  power if true A=.40 (no bias)")
for cap,err,bias in [(1/8,s,0),(1/8,2*s,0),(1/8,2*s,.10),(1/4,s,0),(1/4,2*s,0)]:
    z=(a-bias-cap)/err
    print(*(f'{v:.9g}' for v in (cap,err,bias,z,sf(z),-max(z,0)**2/2,sf(k-z))))
print("Minimum offset to erase rejection at nominal SE, inflation alone, q lower under iid equal harmonics")
print(*(f'{v:.8f}' for v in (a-1/8-k*s,(a-1/8)/(k*s),sqrt(2*(a-k*s)))))
for name,m in [('independent',0),('renew',.125),('common ideal',.5),('common profiled',.4)]:
    print(name,'relative likelihood %.9g'%exp(-.5*((a-m)/s)**2))
# A sequence is one draw. The numerator below counts all binary strings
# with at least t successes with a common denominator den^n.
def tail(n,p,t):
    num,den=p.numerator,p.denominator
    return F(sum(comb(n,j)*num**j*(den-num)**(n-j) for j in range(t,n+1)),den**n)
def design(n,p0,alternatives):
    lo,hi=0,n+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if tail(n,p0,mid)<=F(1,40): hi=mid
        else: lo=mid
    print(n,"threshold",hi)
    for p in [p0]+alternatives:
        pr=tail(n,p,hi)
        print(str(p),'tail %.10g miss %.10g'%(float(pr),float(1-pr)))
    return hi
print("parity including two loss levels with losses counted as failures")
t=design(256,F(9,16),[F(3,4),F(7,10),F(7,10)*F(19,20),F(7,10)*F(9,10)])
print("exploratory return loop, random stabilizer")
b=design(256,F(3,4),[F(1),F(9,10),F(17,20)])
print("transfers with common order vs independently shuffled pulse order")
for n in (2,3,4,8,16,32,64):
    def factor(q):
        return sum(2*(n-d)*q**d for d in range(1,n))/(n*(n-1))
    print(n,"%.10f %.10f"%(factor(F(1,4))/2,factor(F(1,2))**2/2))
