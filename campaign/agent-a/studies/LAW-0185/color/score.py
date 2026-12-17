import numpy as np
from collections import Counter
from fractions import Fraction as Q
from math import factorial,log,sqrt
from scipy.special import i0,i1
def fmt(v):return ' '.join('%.8g'%x for x in np.atleast_1d(v))
def irreps(beta):
    # Tensor by 3 + 3bar. Keep exact rational coefficients through degree 24.
    m=Counter({(0,0):1});z=f=a=0
    for n in range(25):
        w=(beta/6)**n/factorial(n)
        assert sum(t*(x+1)*(y+1)*(x+y+2)//2 for (x,y),t in m.items())==6**n
        z+=w*m[0,0];f+=w*m[0,1]/3;a+=w*m[1,1]/8
        h=Counter()
        for (x,y),t in m.items():
            for u,v in [(1,0),(-1,1),(0,-1),(0,1),(1,-1),(-1,0)]:
                if x+u>=0 and y+v>=0:h[x+u,y+v]+=t
        m=h
    tail=2*beta**25/factorial(25)
    for r in [f,a]:assert (r+tail)/z-r/(z+tail)<Q(1,10**23)
    return np.array([float(f/z),float(a/z)])
def weyl(b,M):
    x,y=np.meshgrid(np.arange(M)*2*np.pi/M,np.arange(M)*2*np.pi/M)
    t=np.exp(1j*x);v=np.exp(1j*y);u=np.exp(-1j*(x+y))
    w=abs((t-v)*(t-u)*(u-v))**2/6
    assert abs(w.mean()-1)<1.e-12
    z=t+v+u
    W=np.exp(b*z.real/3)*w
    return np.array([np.sum(W*z.real/3),np.sum(W*(abs(z)**2-1)/8)])/W.sum()
print('n beta f adj -logF -logA tensionRatio U1 centerK')
for n in [2,3,4,5,8,12]:
    b=Q(3,4)**(n-2)
    f,a=irreps(b)
    b=float(b)
    for M in (32,64):assert max(abs(weyl(b,M)-[f,a]))<1.e-13
    k=2*log((1+2*f)/(1-f))/3
    print(n,fmt([b,f,a,-log(f),-log(a),log(a)/log(f),i1(b)/i0(b),k]))
    if n==2:f1=f;a1=a
print('F product A=1..4',fmt([f1**j for j in range(1,5)]))
print('action free; all stats pooled by count')
data={}
for l in open('sample.log').read().splitlines()[1:]:
    row=l.split()
    k=(row[0],row[1],row[2],row[10])
    data.setdefault(k,[]).append(list(map(int,row[1:])))
print('kind d n smeared maskedU1 maskedZ3 unused/E peel/F peel(n2)/F(n2) mean_n_peeled D26 D36 D38 D48 D410')
for k,L in data.items():
    A=np.array(L)
    n,m,e,h,dup,u,z,P,unused,f,f2,n3,n4,n5,total=A.sum(0)[[1,3,4,5,6,7,8,10,11,12,13,14,15,16,17]]
    full=np.array(data[k[:3]+('0',)])[:,10].sum()
    print(*k,fmt([u/dup,z/dup,unused/e,f/P,f2/full,2+total/f if f else np.nan]),*A[:,18:].sum(0))
    if k==('poisson','4','512','1'):
        print('raw counts related multi unequal mod3 faces peeled n2 extra',h,dup,u,z,P,f,f2,f-f2)
M=np.loadtxt('mc.dat')
print('Monte Carlo fixed graph mixture. Mean block16/64 SE and cold/hot by action and face class')
for d,n in [(2,128),(4,128),(4,512)]:
    for smear in [0,1]:
        B=M[(M[:,0]==d)&(M[:,1]==n)&(M[:,3]==smear)]
        print(d,n,smear,'accept',fmt(B[:,9].mean()))
        for i,name in enumerate(['core2','peel2','all-others']):
            w=B[:,5+i]
            if not sum(w):continue
            x=B[:,10+i*2:12+i*2]
            def se(bs):
                r=x.reshape(-1,bs,2).mean(1).reshape(-1,32//bs if n==128 else 16//bs,2)
                a=w.reshape(len(r),-1).mean(1)
                return np.sqrt(np.sum(a[:,None]**2*r.var(1,ddof=1)/r.shape[1],0))/a.sum()
            def mean(y):return np.average(x[y],axis=0,weights=w[y])
            print(name,fmt(np.r_[np.average(x,axis=0,weights=w),se(1),se(4),mean(B[:,4]==0),mean(B[:,4]==1)]))
