"""Energy-block exchange alternative to LAW-0498. No numpy required."""
from math import sqrt,sin,pi,asin,comb,ceil
from statistics import NormalDist
N=NormalDist()
delta=.1
n=3137
p=[comb(4,j)/16 for j in range(5)]
v=.8*sum(sqrt(x*y) for x,y in zip(p,p[1:]))
def minimum(v):
    return (1-sqrt(1-v*v))/2
def exchange(eta):
    # Signs chosen for same readout in the four populated sectors.
    # Entries a,b of a normalized state are populations of |0,t>, |1,t-1>.
    dist=[0.]*5
    amp=info=0.
    for t in range(1,5):
        a=eta if t%2==0 else 1-eta
        b=1-a
        dist[t]+=a/4
        dist[t-1]+=b/4
        amp+=sqrt(a*b)/2
        info+=a*b
        assert (0+t)==(1+t-1)
    assert abs(sum(dist[::2])-eta)<1e-12 and abs(amp**2-info)<1e-12
    return dist,amp,info
print('Original four cells. P+ difference matched %.8f split 0 power normal %.7f'%(v*sin(delta),N.cdf(v*sin(delta)*sqrt(n)-N.inv_cdf(.995))))
print('minimum even population to fake that amplitude %.9f'%minimum(v))
print('leakage, reference distribution, joint visibility, relative FI, signed split-only difference, z using conservative se, nominal power at 1pct two-sided')
for eta in (0,.001,.01,.05,minimum(v),.25,.5):
    dist,b,h=exchange(eta)
    d=b*sin(delta)
    z=d*sqrt(2*n)
    k=N.inv_cdf(.995)
    pow=N.cdf(z-k)+N.cdf(-z-k)
    print(*['%.7f'%a for a in (eta,*dist,b,h,d,z,pow)])
# Adversarial exact rational check, blocks with arbitrary populations, vacua, unequal weights.
from fractions import Fraction as F
from itertools import product
count=0
for row in product(range(4),repeat=8):
    m=sum(row)
    if not m:continue
    e=F(sum(row[::2]),m)
    h=sum(F(4*x*y,m*(x+y)) for x,y in zip(row[::2],row[1::2]) if x+y)
    assert h<=4*e*(1-e)
    count+=1
print('exact unequal block tests',count)
print('conditional sham upper difference if eta<=.01 %.7f'%(2*sqrt(.01*.99)*sin(delta)))
print('shots per split cell against matched amplitude with that leakage at 90pct power',ceil((N.inv_cdf(.995)+N.inv_cdf(.9))**2/(2*((v-2*sqrt(.01*.99))*sin(delta))**2)))
