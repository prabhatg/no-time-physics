import numpy as np
from scipy.stats import t as student
from scipy.integrate import quad
from math import pi,exp,sqrt
def ci(x):
    return x.mean(0),student.ppf(.975,len(x)-1)*x.std(0,ddof=1)/sqrt(len(x))
def run(g):
    n=g.poisson(27*pi)
    t=3*g.random(n)**.25
    u=g.normal(size=(n,3))
    p=u*(g.random(n)**(1/3)*t/np.linalg.norm(u,axis=1))[:,None]
    sep=(t[:,None]-t)**2
    for x in p.T:sep-=(x[:,None]-x)**2
    layers=((sep>0)&(t[:,None]>t)).sum(1)
    return 4/sqrt(6)*(1-np.exp(-t)@np.array([1,-9,16,-8,0])[layers.clip(max=4)])
def mean(t):
    def inner(r):
        y=pi*(t*t-r*r)**2/24
        return 4*pi*r*r*exp(-y-t)*(1-9*y+8*y*y-4*y**3/3)
    return quad(inner,0,t)[0]
exact=4/sqrt(6)*(1-quad(mean,0,3)[0])
rng=np.random.default_rng(335733)
ys=np.array([run(rng) for _ in range(4096)])
np.savetxt('layer.dat',ys,fmt='%.10g')
print('BD finite cone mean, bias vs infinite, sample, 95%, SE units',exact,exact-.561276867560107,*ci(ys),(ys.mean()-exact)/ys.std(ddof=1)*64)
def rms(x):return np.sqrt(x@x/len(x))
def case(j):
    rng=np.random.default_rng(335901+j)
    rows=[]
    P=rng.uniform(-1,1,size=(720000,2))
    y=rng.random(len(P))*2.56
    for w,s in enumerate([P.mean(1),(P[:,0]-P[:,1])/2,0]):
        Q=P[y<(1+.6*s*s)**2] if w!=2 else P
        for n in (20000,80000,320000):
            assert len(Q)>=n
            U=Q[:n]
            d=(U.argsort(axis=0).argsort(axis=0)+.5)*2/n-1-U
            # Flat duration: central half-width .5. Flat radar: half round trip for h=.3.
            ratios=[np.sqrt(np.mean(np.max(abs(U),axis=1)<h))/h-1 for h in (.5,.3)]
            rows.append([j,w,n,rms(d.mean(1)),rms((d[:,0]-d[:,1])/2),*ratios])
    return rows
table=np.array([case(j) for j in range(12)])
np.savetxt('ranks.dat',table.reshape(-1,7),fmt='%.12g')
for i in range(3):
    v=table[:,3*i:3*i+3,3:(7 if i==2 else 5)]
    print('world',i,'time space (flat also interval/radar fractional RMS)')
    for k in range(3):
        print(int(table[0,k,2]),*ci(v[:,k,:2]),np.sqrt(np.mean(v[:,k,2:]**2,axis=0)))
    for k in [0,1]:
        print('paired change, ratio of means',*ci(v[:,k+1,:2]-v[:,k,:2]),v[:,k+1,:2].mean(0)/v[:,k,:2].mean(0))
np.set_printoptions(precision=11)
