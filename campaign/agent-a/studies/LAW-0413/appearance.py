"""Exact rational NB count ratios and predicted tails via high precision. No oscillation fit."""
from fractions import Fraction as F
from math import exp,log
from scipy.stats import nbinom,poisson
from scipy.optimize import brentq
import mpmath as mp
mp.mp.dps=75
def mpf(x):return mp.mpf(x.numerator)/x.denominator
def test(n,b,d,c,mean,sd):
    # marginalize the uncertain background and an exponential signal mean
    B,D,M=mean*b,sd*d,c*b
    k=(B/D)**2
    p=k/(k+B)
    r=M/(1+M)
    h=[F(1)]
    for j in range(n):
        h.append(h[-1]*(k+j)*(1-p)/(j+1))
    BF=sum(h[j]*(1-r)*r**(n-j) for j in range(n+1))/h[n]
    tail=1-mpf(p)**mpf(k)*mpf(sum(h[:-1]))
    assert abs(nbinom.sf(n-1,float(k),float(p))/float(tail)-1)<1e-10
    return BF,float(tail)
def design(b,d):
    k=(b/d)**2
    nb=nbinom(k,k/(k+b))
    n=int(nb.ppf(.95))+1
    def power(mu):return nb.sf(n-1)+sum(nb.pmf(i)*poisson.sf(n-1-i,mu) for i in range(n))
    assert power(0)<=.05<nb.sf(n-2)
    return n,power(0),brentq(lambda x:power(x)-.9,0,200)
data=[(28,F('4.92'),F('.55')),(6,F('.99'),F('.11'))]
for mean,sd in [(1,1),(1,2),(2,2)]:
    print('background multipliers',mean,sd)
    for c in [1,F('.3'),3,10]:
        (x,t),(y,u)=[test(*a,c,mean,sd) for a in data]
        print('c',c,'BF free/zero T2K %.8g NOvA %.8g joint %.8g inverse %.8g tails %.8g %.8g reject'%(x,y,x*y,1/(x*y),t,u),x*y>10 and min(t,u)<.025)
for n,b,d in data:
    print('threshold %d size %.6g accepted signal at 90%% %.6g'%design(float(b),float(d)))
for b in [1.,5.,20.,100.]:
    print('design b',b,'10pct sd threshold %d size %.5g signal90 %.6g'%design(b,.1*b))
print('zero background SES/BR %.8f'%(1/log(10)))
