from fractions import Fraction as F
from flint import arb as A,ctx
from collections import Counter
from itertools import product
ctx.prec=192
def tk(a):return int((a*10**12).floor().unique_fmpz())
def cv(a):return A(a.numerator)/a.denominator
w=F(29,32)
x=1/w-1
D={}
for k in range(6,30):
    print('k',k)
    D[k]=[]
    for m in [1,2]:
        K=k-1+m*m
        a=A(K).sqrt()
        assert a<6 and a*101/400<A.pi()/2
        t=(a*99/400).cos()**2
        timeout=t**12
        attempts=(1-timeout)/(1-t)
        assert 100*timeout<1
        if k==6 and m==1:assert 100*t**11>1
        # probe 12 and two baryon groups 123,456
        P=F(m*m+1,K)
        M=w*w+(w-w*w)*P
        Q=F(m*m+2,K); R=F(3,K)
        assert Q+R<=1
        b1=w**3*(1+x*Q)
        b2=w**3*(1+x*R)
        b12=w**6*(1+x*(Q+R))
        ratio=b12/(b1*b2)
        assert F(997,1000)<ratio<1
        D[k].append((timeout,attempts,M,ratio))
        print('mode',m,'timeout, attempts upper 1e-12',tk(timeout)+1,tk(attempts)+1,
              'pair',M,'six/split',ratio,'minus log lower 1e-12',tk(-cv(ratio).log()))
    assert D[k][1][2]>D[k][0][2]
# Map every supplied frequency.
G=Counter()
for line in open('order.log'):
    a=line.split()
    if a[0].isdigit() and len(a)>9 and ':' in a[9]:
        n,r,N,reach,k2,k3,k6,one,two=map(int,a[:9])
        c={int(i):int(j) for i,j in [e.split(':') for e in a[9:]]}
        assert sum(c.values())==reach and sum(j for i,j in c.items() if i>=6)==k6
        good=sum(j for i,j in c.items() if i>=6 and 100*(D[i][1][2]-D[i][0][2])>1)
        z=G[(n,int(r!=0))]
        if not z:z=[0]*6+[A(0),A(0)]
        G[(n,int(r!=0))]=[x+y for x,y in zip(z,[1,int(k6>0),k6,int(good>0),good,int(k6==0),
            *[sum(j*D[i][m][0] for i,j in c.items() if i>=6) for m in (0,1)]])]
assert sum(s[0] for s in G.values())==132
print('key n heldout rows readable k6 intervention_orders intervention_sinks blank timeout_counts_upper_1e-12')
for (n,g),s in sorted(G.items()):print('key',n,g,*s[:6],*(tk(a)+1 for a in s[6:]))
print('heldout',*[sum(v[i] for (n,g),v in G.items() if g) for i in range(6)])
print('sum expected timeout upper ticks 1e-12',*[tk(sum(v[i] for (n,g),v in G.items() if g))+1 for i in (6,7)])
