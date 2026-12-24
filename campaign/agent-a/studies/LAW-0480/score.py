"""LAW-0480. Kauten et al. NJP 19 033017 (2017), corrected table 3.
No products of likelihoods. Standard deviations are summary-level estimates.
"""
from math import sin,cos,pi,sqrt,log,erf,asin,exp
from statistics import NormalDist
from csv import DictReader
from scipy.special import log_ndtr
from scipy.optimize import brentq
from scipy.integrate import quad
alpha=1/137.035999
theta=2*pi*alpha
eta=sin(theta)**2
norm=NormalDist()
z=norm.inv_cdf(.995)
def power(d):
    return norm.cdf(d-z)+norm.cdf(-d-z)
def bf(y,s,e):
    return e*(2*y+e)/(2*s*s*log(10))
def flexible(y,s,a):
    # uniform prior on loss [0,a]. CDF difference stable for primary y=0.
    area=(norm.cdf((y+a)/s)-norm.cdf(y/s))
    return log(norm.pdf(y/s)*a/(s*area),10)
def decision(y,s,e):
    passed0=abs(y)<=z*s;passed1=abs(y+e)<=z*s
    if power(e/s)<.99:return 'low-power'
    if passed0 and not passed1 and bf(y,s,e)>=2:return 'reject-H1'
    if passed1 and not passed0 and bf(y,s,e)<=-2:return 'favor-H1-only-vs-H0'
    return 'undecided'
def fmt(*xs):print(' '.join('%.9g'%x for x in xs))
def main():
    print('phase rad, loss, r, critical z, power threshold standardized')
    d99=brentq(lambda d:power(d)-.99,2,7)
    fmt(theta,eta,1-eta,z,d99)
    with open('table3.csv') as f:rows=list(DictReader(f))
    print('regime n, y, s, prediction, residual0, residual1, log10BF01, power')
    for row in rows:
        n=int(row['order']);y=float(row['corrected_kappa']);s=float(row['standard_error'])
        m=(-eta)**(n-2)
        print(row['regime'],n,end=' ')
        fmt(y,s,m,y/s,(y-m)/s,bf(y,s,-m),power(abs(m)/s))
    y=float(rows[0]['corrected_kappa']);s=float(rows[0]['standard_error'])
    print('primary log10 two-sided p at H1 (Gaussian model only)')
    fmt((log(2)+log_ndtr(-abs(y+eta)/s))/log(10))
    print('bias SD in SE, total SD, z1, log10BF01, power, decision')
    for k in [0,1,10,15,30,100]:
        sig=s*sqrt(1+k*k)
        print(k,*['%.9g'%v for v in [sig,eta/sig,bf(y,sig,eta),power(eta/sig)]],decision(y,sig,eta))
    print('prior width, log10BF0free, BF0free, log10BFfree-conventional, posterior loss 95%')
    for a in (1,.01,.001):
        l=flexible(y,s,a)
        ev=quad(lambda q:norm.pdf(q),0,min(a/s,15),epsabs=1e-13)[0]/a
        assert abs(norm.pdf(0)/s/ev/10**l-1)<1e-10
        fmt(a,l,10**l,0.,s*norm.inv_cdf(.5+.95*(norm.cdf(a/s)-.5)))
    print('systematic SD/SE at power gate, BF gate and absolute test gate')
    fmt(*(sqrt((eta/(s*d))**2-1) for d in (d99,sqrt(2*log(100)),z)))
    print('fixed compensating bias to pass absolute H1, max absolute pair dilution to pass, min dilution for power')
    fmt(eta-z*s,z*s/eta,d99*s/eta)
    print('conservative log10 BF01 allowing half-last-digit rounding, and residual1')
    fmt(bf(-.05e-5,3.15e-5,eta),(eta-.05e-5)/3.15e-5)
    print('principal phase 95% rad (uniform loss), T1 amplitude fraction')
    fmt(asin(sqrt(s*norm.inv_cdf(.975))),asin(sqrt(s*norm.inv_cdf(.975)))/theta)
    # Half-width of the accepted region for zero noise-free primary.
    assert decision(0,s,eta)=='reject-H1'
    assert decision(-eta,s,eta)=='favor-H1-only-vs-H0'
    assert decision(-eta/2,s,eta)=='undecided'
    assert decision(0,s,0)=='low-power'
    print('controls H0, H1, neither, common kicks passed')
if __name__=='__main__':main()
