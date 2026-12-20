"""Full orders and counts. Independent of FFT and both truncations."""
from math import comb
from flint import ctx,arb as A
ctx.prec=2048
L=64
N=512
v=[min(A(1),A(4)/(k+1)) for k in range(N+1)]
coef=[]
for j in range(1,N+1):
    v=[y-x for x,y in zip(v,v[1:])]
    r=N-j
    mean=sum(x*comb(r,k)*63**(r-k) for k,x in enumerate(v))/64**r
    coef.append(mean**2*comb(N,j)/64**j)
def poly(x):
    y=A(0)
    for c in reversed(coef): y=(y+c)*x
    return y
wt=[(A.pi()*i/32).cos() for i in range(L)]
m=[1]+[0]*63
for t in range(261):
    if t in (0,259,260):
        p=[poly(A(x)/4**t-A(1)/64) for x in m]
        q=sum(x*y for x,y in zip(p,wt))
        if not t:
            print('uniform',sum(p).str(22),'nonuniform',q.str(22))
            assert sum(p)<A('.005') and A('.029')<q<A('.030')
            start=q
        else:
            print(t,(start-q).str(22))
            lo,hi=('.01599054','.01599056') if t==259 else ('.01602334','.01602336')
            assert A(lo)<start-q<A(hi)
    m=[m[i-1]+2*m[i]+m[(i+1)%L] for i in range(L)]
