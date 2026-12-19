from math import comb,pi,exp,log,factorial,fsum
from collections import Counter
from itertools import permutations
from induce import records,g
from flint import arb,ctx
ctx.prec=144
def amplitude(n,k):
    return 4/pi**2*log((k+.5)/(n//2-k+.5))

for n in [30,50,80]:
    data=[(comb(n//2,k)**2,amplitude(n,k)**2) for k in range(n//2+1)]
    assert sum(t for t,x in data)==comb(n,n//2)
    def chi(a):
        return fsum(t*x*exp(a*x) for t,x in data)/fsum(t*exp(a*x) for t,x in data)
    print('uniform n chi shift',n,'%.11g %.11g'%(chi(0),chi(.975*pi/12)-chi(0)))
def expand(p):
    return [10*i+j for i in p for j in range(10)]
P=expand([0,1,5,3,4,2,6,7])
Q=expand([0,1,4,5,3,2,6,7])
M=expand([0,1,4,2,3,5,6,7])
assert all((i<j and P[i]<P[j])==(M[i]<M[j] and Q[M[i]]<Q[M[j]]) for i in M for j in M)
a,b=records(P),records(Q)
assert a[2:7]==b[2:7] and (a[0],b[0])==(30,20)
print('isomorphic k k x ratio',a[0],b[0],'%.11g %.11g'%(a[1],exp(.975*pi/12*a[1]**2)))

rows=[list(map(int,s.split())) for s in open('content.dat')]
for n in [4,6,8,10]:
    hist={(c,b,T,R,k):m for N,c,b,T,R,k,m in rows if N==n}
    assert sum(hist.values())==factorial(n)
    if n<=6:
        check=Counter()
        for p in permutations(range(n)):
            k,x,e,c,T,*_=records(p)
            R=sum(p[i]<p[j] for i in range(n) for j in range(i+1,n))
            check[c,e-n+c,T,R,k]+=1
        assert check==hist
    for connected in [False,True]:
        table=[(b,T,R,amplitude(n,k),m) for (c,b,T,R,k),m in hist.items() if c==1 or not connected]
        counts=Counter()
        for b,T,R,x,m in table:
            assert (b==0)==(T==1)
            counts[T]+=m
        f=counts[1]
        print('n connected total forest',n,int(connected),sum(counts.values()),f)
        def delta(S):
            return arb(f)-sum(m/arb(T).sqrt()**S for T,m in counts.items() if T>1)
        for j in range(65):
            if delta(j)>=0:break
            assert delta(j)<0
        else: raise ValueError('threshold missing')
        print('first half',j)
        for S in [0,1,2,4,8,16,32,'gauge']:
            weights=[m*(exp(g*b) if S=='gauge' else T**(-S/2)) for b,T,R,x,m in table]
            def mean(fn):
                return fsum(w*fn(*r) for w,r in zip(weights,table))/fsum(weights)
            mu=mean(lambda b,T,R,x,m:x)
            v=mean(lambda b,T,R,x,m:(x-mu)**2)
            if S==0: base=v
            if n==6 and not connected and S in (1,'gauge'):
                assert abs(v-base-(.005514 if S==1 else .005188))<1e-6
            print(S,'forest rel shift','%.11g %.11g %.11g'%(mean(lambda b,*_:b==0),mean(lambda b,T,R,*_:R)/comb(n,2),v-base))
