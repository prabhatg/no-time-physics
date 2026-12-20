"""Independent null plaquette calculation. No study files are read."""
from math import factorial, pi, sqrt
from hashlib import sha256
from fractions import Fraction as F
import numpy as np
import mpmath as mp

mp.mp.dps=65
def moment(n):
    return F(4**n*factorial(n)**2,factorial(2*n+1)*(2*n+1))
assert moment(1)==F(2,9) and moment(2)==F(8,75)
assert moment(1)*F(3,4)/4/8 == F(1,192) # 3/4 × 1/4 × 1/8
assert (2+4)*F(1,12)/3==F(1,6)
print('pi times quadratic coefficient at T=1',-F(1,192),'T8',-F(1,1152))
def dark(t):
    return sum((-1)**(n+1)*t**(2*n)*mp.mpf(moment(n).numerator)/moment(n).denominator/(2*factorial(2*n)) for n in range(1,45))
def a(t):return 18*dark(t)/t**2
def var(t,M):
    d=dark(t)
    s=d-dark(2*t)/4
    return (18/t**2)**2*(s-d*d+(d-s)/M)
def reference(t,M):
    k=t/2
    cov=18**2/(t*t*k*k)*((2*dark(t)+dark(k)-dark(3*k))/4-dark(t)*dark(k))
    v=var(t,M)
    h=var(k,M)
    return [(a(t),v),((4*a(k)-a(t))/3,(16*h+v-8*cov)/9)]
def draw(n):
    # Polar cosine of u. Conditional on u, the v projection on the
    # transverse cross axis has another independent uniform cosine.
    z,w=rng.uniform(-1,1,(2,n))
    return np.sqrt(1-z*z)*w
def raw(t,c,shots):
    p=np.sin(t*c/2)**2
    return 18/t**2*(p if shots==0 else rng.binomial(shots,p)/shots)
def info(z):return ' '.join('%.9g'%x for x in z)
N=65536
rng=np.random.default_rng(34390)
print('beta shots estimator expected SE RMS target_pass sample_mean sample_SE sample_z min max empty digest_SHA256_float64le')
for arg in ('.01','.1','.5','1','2'):
    b=mp.mpf(arg)
    c=draw(N)
    # Independent direction integral: sinc averaging over v, then u.
    ref=mp.quad(lambda z:(1-mp.sinc(b*mp.sqrt(1-z*z)))/2,[0,1])
    assert abs(ref-dark(b))<mp.mpf('1e-56')
    for shots in (0,1,32):
        values=reference(b,(shots or mp.inf))
        y=raw(float(b),c,shots)
        h=raw(float(b)/2,c,shots)
        for name,z,(mean,v) in zip(('direct','two_span'),(y,(4*h-y)/3),values):
            se=mp.sqrt(v/N)
            rms=mp.sqrt((1-mean)**2+v/N)
            print(arg,shots,name,info([mean,se,rms]),rms<.01,info([z.mean(),z.std(ddof=1)/sqrt(N),(z.mean()-float(mean))/float(se),z.min(),z.max()]),int((z==0).sum()),sha256(z.astype('<f8').tobytes()).hexdigest())
print('area-law rival, target sigma=1, center Poisson rate=2/3')
for area in (.1,1,4,10):
    # Event count expectation via direct summation.
    mu=mp.mpf(2)/3*area
    w=mp.exp(-mu)*sum((-mu/2)**n/factorial(n) for n in range(100))
    assert abs(w-mp.exp(-area))<mp.mpf('1e-50')
    print('area fundamental adjoint',info([area,w,1]))
print('delta/r mean_dark residual_r2 ratio_to_leading')
for d in [1,.1,.01,.001]:
    s=mp.mpf(d)
    loss=mp.quad(lambda a:a*(1-mp.exp(-s*a))/4,[0,2])
    v=3*loss/s**2
    print(info([d,loss,v,v*s/2]))
