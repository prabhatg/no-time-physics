from fractions import Fraction as F
from flint import arb as A,ctx
from math import comb
ctx.prec=160
def tick(x,p=12):return int((x*10**p).floor().unique_fmpz())
def root(x):
    if x<=0:return A(0)
    y=A(x.numerator)/x.denominator
    return y*y.sqrt()
def modes(j):return [(32-j,32-j),(32+j,32+j)]
def line(j,x):
    return 1+sum(w*root(1-(s-8)*x/32) for s,w in modes(j))/1024
n=2048
ends=[F(32*i,17*n) for i in range(n+1)]
target=[line(0,x) for x in ends]
split=[line(7,x) for x in ends]
def upper(x):
    # Outward integer upper tick even if two values are too close to compare.
    u=int(float(x)*1e10)+2
    assert x<u/A(10**10)
    return u
u=max(max(upper(split[i]/target[i+1]-1),upper(1-split[i+1]/target[i])) for i in range(n))
assert u<10**8
print('all magnetic relative errors below 1e−10 ticks',u)
def select(j):
    v=[(s,w*root(F(50-s,32))/1024) for s,w in [(8,1024)]+modes(j)]
    total=sum(w for s,w in v)
    accepted=sum(w/(1+A(10000)*(s-32)**2/1024) for s,w in v)
    print('j total, accepted, fraction floor 1e−12',j,*map(tick,[total,accepted,accepted/total]))
    return accepted/total
p=select(0)
r=select(7)
assert p>r
def fail(n,k,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k))
# P(count < k | target) and P(count >= k | split).
e=1/A(40)
for N in range(1,4001):
    for k in range(1,min(12,N)+1):
        a=fail(N,k,p)
        if a>e:break
        b=1-fail(N,k,r)
        if b<e and a<e:break
    if a<e and b<e:break
assert a<e and b<e
print('N k error floor 1e−12',N,k,tick(a),tick(b))
# Exclude k>12 at smaller n by monotonicity of binomial lower tail.
assert fail(N,12,p)>e
for n in range(1,N):
    for k in range(1,min(12,n)+1):
        assert fail(n,k,p)>e or 1-fail(n,k,r)>e
print('unknown target efficiency for mimicry floor 1e−12',tick(r/p))
