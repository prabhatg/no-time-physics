"""Second, purely integer check of the gauge challenge. Outward box propagation.
Scaled Gaussian intervals have format (real lo,real hi,imag lo,imag hi)."""
import numpy as np,gzip,json
from math import factorial
from shared import get
from common import covers
S=10**13
def mul(a,b,c,d):
    t=(a*c,a*d,b*c,b*d)
    return min(t),max(t)
def times(x,y):
    a,b=mul(*x[:2],*y[:2])
    c,d=mul(*x[2:],*y[2:])
    e,f=mul(*x[:2],*y[2:])
    g,h=mul(*x[2:],*y[:2])
    return a-d,b-c,e+g,f+h
def scale(x,d):return x[0]//d,-(-x[1]//d),x[2]//d,-(-x[3]//d)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def arc(t,d):
    # Taylor through 32, exact outward division of each monomial.
    # For a real argument the integral remainder per component is <= |t/d|^33/33!
    assert abs(t)<=3*d and S*3**33<factorial(33)
    a=b=c=e=0
    p=S;q=1
    for j in range(33):
        if j%2:c+=p//q;e-=(-p)//q
        else:a+=p//q;b-=(-p)//q
        p*=t if j%2==0 else -t
        q*=d*(j+1)
    return a-1,b+1,c-1,e+1
n,k,cert=json.load(gzip.open('case1024_68.json.gz'))
p,R=get(4,n,0)
P=np.rint(p*10**7).astype(np.int64).tolist()
v=[tuple(map(int,line.split())) for line in open('direction.txt')]
norm=sum(x*x+y*y for x,y in v)
assert len(v)==2*n and norm>0 and (n,k)==(1024,68)
L=covers(R)
C={}
for i,j in zip(*np.where(L)):
    t,x=P[i][:2];u,y=P[j][:2]
    C[i,j]=arc(13*(t*y-u*x),20*10**14)
low=high=0
for j,idx,((d,A),(e,B)) in cert:
    w={j:(S,S,0,0)};count={j:1}
    for i in reversed(idx):
        m=[b for b in np.flatnonzero(L[i]) if b==j or R[b,j]]
        count[i]=sum(count[b] for b in m)
        a=(0,0,0,0)
        for b in m:
            a=add(a,times(C[i,b],w[b]))
        w[i]=scale(a,S)
    for l in range(2):
        val=(0,0,0,0)
        for t,i in enumerate(idx):
            factor=scale(w[i],count[i])
            for q in range(2):
                x,y=v[2*i+q]
                a,b=A[2*l+q][t]*e,B[2*l+q][t]*d
                val=add(val,times(factor,times((a,a,b,b),(x,x,y,y))))
        r,s,u,z=scale(val,d*e)
        for a,b in [(r,s),(u,z)]:
            assert a<=b
            low+=max(a,0,-b)**2
            high+=max(a*a,b*b)
den=norm*S*S
assert 1005*den<1000*low<=1000*high<1007*den
print(low,high,den)
