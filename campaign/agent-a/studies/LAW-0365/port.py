"""Analytic carrier and independent favorable Poisson meter. No primary code."""
from fractions import Fraction as F
from math import comb, sqrt, log, ceil, sin, radians, exp
import numpy as np
from scipy.stats import poisson

def h2(a,b):
    # a and b positive scale factors, affine history; beta-weighted fourth power
    W=sum(F(6*comb(4,k),(k+2)*(k+3))*a**(4-k)*(b-a)**k for k in range(5))
    return (a*b)**2/W

def h(r):
    return sqrt(h2(F(1),r))
station=[1+F(i,3) for i in range(4)]
A={(i,j):h2(a,b) for i,a in enumerate(station)
                  for j,b in enumerate(station) if i<j}
print('i j H H^2')
for (i,j),q in A.items():
    print(i,j,'%.10f'%sqrt(q),q)
assert A[0,3]==F(140,201)
Q=A[0,2]*A[1,3]/(A[0,3]*A[1,2])
print('four-arm ratio %.10f squared'%sqrt(Q),Q)
print('D log10P0 Pover P1pct meanA clipA clipPower addedNoise')
p=float(A[0,3])
for D in (10,100,1000,10000):
    mu=D/p
    k=np.arange(int(2*mu+50)+1)
    # Start at mode, recursively compute and normalize. Omitted probability and
    # omitted first moment (divided by mu) bounded by exact Poisson survival.
    m=int(mu)
    w=np.zeros(len(k))
    w[m]=1.
    w[:m]=np.cumprod(k[m:0:-1]/mu)[::-1]
    w[m+1:]=np.cumprod(mu/k[m+1:])
    w/=w.sum()
    assert poisson.sf(int(k[-1])-1,mu)<1.e-13
    power=k/mu
    assert abs(w@power-1)<1.e-12
    amp=np.sqrt(power)
    clip=np.minimum(1,amp)
    covered=(10000*140*k>=99**2*201*D)&(10000*140*k<=101**2*201*D)
    print(D,*('%.9f'%v for v in [-mu/log(10),w@(140*k>201*D),w@covered,
         w@amp,w@clip,w@(clip**2),w@np.maximum(k/D-1,0)]))
r=[1+F(64,64+i) for i in range(4)]
new=h(r[0])*h(r[1])
shared=h(r[0]/r[1])
print('early-late shared, reset, first squared mean')
print('%.10f %.10f %.10f'%(shared,new,h(r[0])**2))
def prod(xs):
    v=1.
    for x in xs: v*=x
    return v
d=[(1-h(t*t))/2 for t in r]
print('single-bin sine squared',*['%.10f'%q for q in d])
print('efficiency delta_phase signal_upper_null signal_lower_rival gap blocks_for_one_pct_sum')
for eta in (1.,.9):
    for deg in (0,1,5):
        from math import cos
        e=radians(deg)
        # Conditional mean sin(phi+e) times efficiency for each launch.
        b=eta**4*prod(map(h,r))*sin(e)**4
        g=eta**4*prod(d)*cos(e)**4
        gap=g-2*b
        assert gap>0
        n=ceil(8*log(200)/gap**2)
        assert 2*exp(-n*gap*gap/8)<=.01
        print(eta,deg,'%.10f %.10f %.10f'%(b,g-b,gap),n)
# Exploratory robustness threshold for four independently calibrated arms.
from math import tanh
print('two-model disjoint arm tolerance %.10f'%tanh(log(sqrt(Q))/8))
for e in (.004,.01):
    c=((1+e)/(1-e))**2
    print('e bare_low corrected_high',e,'%.10f %.10f'%(sqrt(Q)/c,c))
# Exploratory attack after reading protocol.md. Pair and quadruple random tapes.
print('mu m R bound independent antithetic fourth_excess_raw fourth_excess_scaled')
k=np.arange(500)
for mu in (2,4,8,16,64):
    m=mu//2
    w=poisson.pmf(k,mu)
    p=np.minimum(1,m/(1.+k))
    eff=w@p
    ratio=1+(w@(p*(k-mu)))/eff
    v=w@(p-eff)**2/eff**2
    B=(1-ratio)**2/mu
    survival=poisson.sf(k,mu)
    two=v-(w@np.minimum(p,1-p)**2)*sum(survival**2)/(mu*eff)**2
    four=(w@(p*(1-p))**4)*sum(survival**4)
    assert two<B<v and four>0
    assert poisson.sf(498,mu)<1e-100
    print(mu,m,*('%.10f'%x for x in (ratio,B,v,two,four,four/(mu*eff)**4)))
