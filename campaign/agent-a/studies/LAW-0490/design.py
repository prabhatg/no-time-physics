"""Exact integer binomial sums. No empirical counts. Favorable label is EC at low boost."""
from math import comb
from fractions import Fraction as F
def tail(n,k,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k,n+1)),b**n)
def design(n,jitter):
    # common odds ratio q in [1/J,J], J>=1. Maximum upper-tail null is at q=1/J.
    p0=jitter/(1+jitter)
    p1=1/(1+F(10,13)*jitter)
    lo,hi=n//2,n
    while hi-lo>1:
        m=(lo+hi)//2
        if tail(n,m,p0)<=F(1,200): hi=m
        else: lo=m
    size=2*tail(n,hi,p0)
    power=tail(n,hi,p1)+tail(n,hi,1-p1)
    assert size<=F(1,100) and 2*tail(n,hi-1,p0)>F(1,100)
    print('N %d J %s reject <=%d or >=%d size bound %.8g worst power %.8g'%(n,jitter,n-hi,hi,size,power))
    return power
assert design(960,F(1))>F(9,10)
design(960,F(51,50))
assert design(1300,F(51,50))>F(9,10)
# Expected resource burden only. Perfect matching, independent, other losses recorded.
for ratio in (F(1),F(10,13)):
    h=F(136,100)
    l=h/ratio
    discord=(h+l)/((1+h)*(1+l))
    print('odds ratio',ratio,'discordance',float(discord),'expected ions at 100%,80% independent retention',*[round(2600/float(discord)/p**2,1) for p in (1,.8)])
# Unknown rest calibration and fixed relative efficiency drop out. Illustrative positions.
for x in (F(0),F(1),F(9)):
    L,M,H=F(110,100),F(1265,1000),F(143,100)
    A,B,C=[(1+x)/(g+x) for g in (L,M,H)]
    assert 2/B==1/A+1/C and (H*C/A-L)/(1-C/A)==x
    print('race x',x,'high/low',float(C/A),'middle/low',float(B/A))
