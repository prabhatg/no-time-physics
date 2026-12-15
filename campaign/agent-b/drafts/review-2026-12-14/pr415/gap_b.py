# Agent B independent check of LAW-0189's isolated-gap spectral counterexample, in exact rationals.
from fractions import Fraction as F
import math
nodes=[F(j*j) for j in range(1,18)]
def L(j,y):
    v=F(1)
    for i,n in enumerate(nodes):
        if i!=j: v*=(y-n)/(nodes[j]-n)
    return v
z=lambda y:F(4,5)-y/400
def corr(spec,t,T=16): return sum(w*(z(y)**t+z(y)**(T-t)) for y,w in spec)
def spectra(x):
    I=[(x,F(1,2))]+[(n,F(1,34)) for n in nodes]
    II=[(2*x,F(1,2))]+[(n,F(1,34)+(L(j,x)-L(j,2*x))/2) for j,n in enumerate(nodes)]
    return I,II
M=math.log(5/4)
minw=F(1); worst=0
for xs in [F(1,10**6),F(1,10**4),F(1,1000),F(1,300),F(1,128)]:
    I,II=spectra(xs)
    assert sum(w for _,w in I)==1 and sum(w for _,w in II)==1
    minw=min(minw,min(w for _,w in II))
    same=all(corr(I,t)==corr(II,t) for t in range(17))
    d17=float(corr(I,17,T=17)-corr(II,17,T=17))      # one more lag at a longer period
    d18=[float(corr(I,t,T=18)-corr(II,t,T=18)) for t in range(19)]
    print(f"x={float(xs):.3e}: all 17 period-16 lags identical exactly: {same}; min weight in II {float(min(w for _,w in II)):.5f}; period-18 max |difference| {max(map(abs,d18)):.3e}")
print(f"smallest heavy weight over tested x: {float(minw):.5f} (claimed lower bound 1/34-1/64 = {1/34-1/64:.5f})")
# speeds: E(a x) = -log z(a x), x = 320 q/(2M + 128*320 q)
for a in [1,2]:
    for q in [1e-8,1e-6]:
        x=320*q/(2*M+128*320*q); E=-math.log(4/5-a*x/400); E0=M
        print(f"model {'I' if a==1 else 'II'} q={q:g}: (E^2-E0^2)/q = {(E*E-E0*E0)/q:.6f}")
# How do the two rivals look at the momenta actually measured (box L=8, one axis)?
for L in [4,8,64,1024]:
    p=2*math.pi/L; q=4*math.sin(p/2)**2
    x=320*q/(2*M+128*320*q)
    for a in [1,2]:
        E=-math.log(4/5-a*x/400)
        print(f"L={L:>4d} p={p:.4f}: model {'I' if a==1 else 'II'} apparent speed^2 (E^2-M^2)/q = {(E*E-M*M)/q:.3e}")
