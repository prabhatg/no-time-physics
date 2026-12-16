from math import pi,sqrt
from numpy.random import Generator,PCG64
import numpy as np

def read(reference,clock,a,b,ab,ba):
    if min(reference,clock,a,b,ab,ba)<=0:return None
    x=(clock/reference)**.25
    mean=((a/reference)**.25+(b/reference)**.25)/2
    s,t=(ab/reference)**.5,(ba/reference)**.5
    shift=(s-t)/(4*mean)
    l2=mean**2+shift**2-(s+t)/2
    if l2<=0:return None
    return x,mean,shift,sqrt(l2)

rng=Generator(PCG64(21403))
n=2**21
def volume(T):return pi/24*T**4
N,T,Tp=[int(rng.poisson(n*volume(x))) for x in [1,1/sqrt(2),.8/sqrt(2)]]
# Uniform sprinkling in a covering diamond, half span 1.05, center (.0,.35,0,0).
R=1.05
K=rng.poisson(n*volume(2*R))
print('reference clock shifted-clock enclosing-arm',N,T,Tp,K)
totals=np.zeros(7,dtype=np.int64)
for i in range(0,K,100000):
    size=min(100000,K-i)
    radius=R*rng.random(size)**.25
    time=(R-radius)*(2*rng.integers(0,2,size=size)-1)
    vec=rng.normal(size=(size,3))
    vec*=(radius*rng.random(size)**(1/3)/np.sqrt((vec**2).sum(axis=1)))[:,None]
    z=vec[:,0]+.35
    perp=(vec[:,1:]**2).sum(axis=1)
    def masks(center,left,right):
        r=np.sqrt((z-center)**2+perp)
        return time>left+r, time<right-r
    a0,a1=masks(0,-.5,.5)
    cells=[a0&a1]
    for l in [.7,.56]:
        b0,b1=masks(l,-.5,.7)
        cells.extend((b0&b1,a0&b1,b0&a1))
    totals+=np.count_nonzero(cells,axis=1)
A,B,AB,BA,C,AC,CA=map(int,totals)
print('A B AB BA Bprime ABprime BprimeA',A,B,AB,BA,C,AC,CA)
for m,t in [(1,T),(.8,Tp)]:
    for l,counts in [(.7,[B,AB,BA]),(.56,[C,AC,CA])]:
        y=read(N,t,A,*counts)
        print('target clock and arm; inferred clock, mean gate, offset, arm',*[f'{v:.7f}' for v in [m/sqrt(2),l,*y]])
        assert abs(y[0]/(m/sqrt(2))-1)<.1 and abs(y[3]/l-1)<.1
