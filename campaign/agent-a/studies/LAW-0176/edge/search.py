from itertools import product
from math import log
def conv(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return tuple(z)
def args(l):
    return [x for x in product(range(-2,3),repeat=l) if x[0]>0 and x[-1] and x!=x[::-1] and x!=tuple(-i for i in x[::-1])]
def mom(c,k):
    return sum(a*a*(2*j-len(c)+1)**k for j,a in enumerate(c))
def diff(x,y):
    return sum((b*b*log(b*b) if b else 0)-(a*a*log(a*a) if a else 0) for a,b in zip(x,y))/mom(x,0)
for n in range(2,6):
    A=args(n)
    count=0
    best=(0,)
    for i,a in enumerate(A):
        for b in A[i:]:
            x=conv(a,b);y=conv(a,b[::-1])
            if mom(x,1) or mom(y,1) or mom(x,2)!=mom(y,2) or not sum(u*v for u,v in zip(x,x[1:])):continue
            count+=1
            best=max(best,(abs(diff(x,y)),a,b,x,y))
    print('length',n,'candidates',count,'best',best,flush=True)
    if best[0]>.03:break
