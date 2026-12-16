"""Numerical bridge. Common angle centered on one source. Units mu=1."""
import numpy as np
from math import pi,log,sqrt,exp
from scipy.special import kve,ive
from scipy.integrate import quad
s=13.2910390806844
W=114.541400359016
B=8*log(2)/3
a=.25
p=32
def density(m):
    acc=0
    for x,n,k in [(.5,64,0),(1,0,64),(2,84,0),(4,0,11),(8,2,0)]:
        v=sqrt(max(0,1-4*x/(m*m)))
        acc+=n*v**5+k*v**3*(5-2*v*v)
    return acc*2*m/(30*B)
def integrate(fn):
    nodes=[sqrt(2),2,sqrt(8),4,sqrt(32),7,10,16,25,40,65,90]
    return sum(quad(lambda m:density(m)*fn(m),lo,hi,epsabs=1e-42,epsrel=1e-9)[0] for lo,hi in zip(nodes,nodes[1:]))
def f(*l):return ' '.join('%.9g'%q for q in l)
print('b, infinite stencil phase: 5mass, atom, reversed, phase->count contrast')
for b in [2,4,8,10,20]:
    def mean(m):
        return kve(0,m*b)*exp(-m*b)*(ive(0,m*a)*exp(m*a)-1)
    five=2*p*integrate(mean)
    atom=2*p*W*mean(sqrt(s))
    assert five>0 and atom>0
    if b>=10:assert max(five,atom)<.005
    print('circle',b,f(five,atom,-five,-five/16))
    for n in [4,8,16,32]:
        # sample angular harmonics; use log1p for very small aliases
        pure=-2*p*np.log1p(-(a/b)**n)/n
        radii=np.abs(b+a*np.exp(2j*pi*np.arange(n)/n))
        def fn(m):
            return np.mean(kve(0,m*radii)*np.exp(-m*radii))-kve(0,m*b)*exp(-m*b)
        measured=2*p*integrate(fn)+pure
        # positivity and power series I_n at a'=b/2 bound angular aliases
        bound=pure+2*p*(2*a/b)**n*25/(B*(b/2)**2)
        assert abs(measured-five)<bound+1e-12
        print('finite N massless measured bound',n,f(pure,measured,bound))
print('probe/source null momentum ratio',f(32*4*2*pi/B))
# Physical localization screen in unit parent background, not a collapse criterion.
for h in [1,10,1000]:
    p=32/h
    E=1/(4*2*pi/B)
    print('h, weak witness ratio, diffraction floor for fixed 0.25 width',h,f(p/E,1/(2*a*p)))
