from fractions import Fraction as F
import numpy as np
from common import intervals
from sprinkle import paired
from collections import Counter
from csv import DictReader
from flint import arb as A,ctx
ctx.prec=160
w=F(29,32)
def arb(y):return A(y.numerator)/y.denominator
def tick(x):return int((10**12*x).floor().unique_fmpz())
old={}
for line in open('loops.log'):
    f=line.split()
    if f[0].isdigit():
        n,r,N,paths,ones,two,top,read,*tubes=map(int,f)
        old[n,r]=(N,paths,ones,two,top,read)
totals=Counter()
groups=Counter()
print('n r N reachable-sinks k2 k3plus k6plus one-area two-area occupancies_k:count')
for row in DictReader(open('panel.csv')):
    if row['d']!='4' or row['mode']!='poisson':continue
    n,r=int(row['n']),int(row['r'])
    P,R,g,_=paired(4,n,r)
    N=len(P)
    assert [sum(g==j) for j in range(6)]==[int(row['h'+j]) for j in 'ASMCEH']
    t,x,y,z=np.rint(P[g==4]*10**7).astype('int64').T
    for tag,name in [(7400000,'inner'),(9800000,'outer')]:
        assert sum((t-10**7)**2>(x-tag)**2+y*y+z*z)==int(row[name])
    L=R & (intervals(R)==0)
    paths=L[0].astype('int64')@L
    ks=[int(k) for k in paths if k]
    b=Counter(ks)
    ones=sum(k-1 for k in ks)
    previous=sum(max(0,k-2) for k in ks)
    assert (N,sum(ks),ones,previous,max(ks),int(previous>0))==old[n,r]
    two=sum((k-1)*(k-2)//2 for k in ks)
    h=sum(k>=3 for k in ks)
    a=sum(k>=6 for k in ks)
    if r:totals.update(ks)
    groups[n,bool(r)]+=np.array([1,int(ones>0),int(h>0),int(a>0),ones,two,h,a,b[3]])
    print(n,r,N,len(ks),b[2],h,a,ones,two,*[f'{i}:{j}' for i,j in sorted(b.items())])
print('summary n heldout N single triple six one-area two-area sinks3+ sinks6+ sinks3')
for k,g in sorted(groups.items()):print('summary',k[0],int(k[1]),*g)
assert sum(v[0] for v in groups.values())==132
print('k heldout_sinks M B S6 S6/B^2 minus_log_ratio ticks_1e-12')
for k,n in sorted(totals.items()):
    if k<3:continue
    x=(1-w)/(w*k)
    M=w*w*(1+2*x)
    B=w**3*(1+3*x)
    assert B**2<M**3
    if k<6:
        print(k,n,int(10**12*M),int(10**12*B),-1,-1,-1)
        continue
    S=w**6*(1+6*x)
    ratio=S/(B*B)
    assert F(99,100)<ratio<1
    print(k,n,int(10**12*M),int(10**12*B),int(10**12*S),int(10**12*ratio),tick(-arb(ratio).log()))
