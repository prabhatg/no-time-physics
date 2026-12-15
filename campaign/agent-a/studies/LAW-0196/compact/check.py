"""Separate checker. No binary floating point or imports from the proposer."""
from fractions import Fraction as F
from math import factorial, comb
from collections import deque
from itertools import permutations, product
from pathlib import Path


def exp_lo(q):
    return sum(q**j/factorial(j) for j in range(80))


def exp_hi(q):
    return exp_lo(q)+2*q**80/factorial(80)  # 0..16 only


def atan_bounds(t):
    # Bounds on arctan(1/t) via integrating the geometric sum.
    a = sum(F((-1)**i, (2*i+1)*t**(2*i+1)) for i in range(14))
    return a, a+F(1,29*t**29)


lines = Path('table.txt').read_text().splitlines()
assert len(lines)==4
alpha=F(768,10000)
lo,hi=[4*sum(x) for x in zip(atan_bounds(2),atan_bounds(3))]
# arctan(1/2)+arctan(1/3)=pi/4
assert F(314,100) < lo < hi < F(22,7)
# Integral L=sqrt(pi/512), tail <= exp(-128)/256.
assert (F(783,10000)+F(1,256*2**128))**2 < lo/512
assert hi/512 < F(281,1000)**4
assert exp_hi(alpha) < F(108,100)
x = (1+F(8,100)*F(281,1000))/(256*F(783,10000))
c = F(101,100)
q = c*exp_hi(alpha/2)*x
assert q*q < c*c*x
a,b = map(int,lines[0].split()[-2:])
assert a>b>0
for i,j in enumerate((a,b)):
    t=F(j,2*10**6)
    v=1-100*(t+t**3/6+t**5/120+t**7/5040*2)**2
    assert v>0 and (v>q if i==0 else v*v>c*c*x)
print('tilted radial comparison and two outward mass floors verified')
d=F(151,100)
def weight(k):
    return F(1,54*2**k*factorial(k)**2)
all_self=normal=0
for mask in range(16):
    k=mask.bit_count()
    r=weight(k)*2**k*factorial(k)
    all_self+=r
    if mask&8:
        normal+=r
h=F(int(lines[1].split()[-1]),10**6)
assert 1<6*(d-normal)-2<sum(h**n/factorial(n) for n in range(0,30,2))
print('finite conductor subspace ceiling verified')


def bfs(k,a):
    # Shortest distance to any cancelling reference via adjacent swaps.
    queue=deque()
    D={}
    for p in permutations(range(a,k)):
        z=tuple(range(a))+p
        D[z,z]=0
        queue.append((z,z))
    while queue:
        x0,y0=queue.popleft()
        for j in range(k-1):
            def sw(z):
                return z[:j]+(z[j+1],z[j])+z[j+2:]
            for u in ((sw(x0),y0),(x0,sw(y0))):
                if u not in D:
                    D[u]=D[x0,y0]+1
                    queue.append(u)
    assert len(D)==factorial(k)**2
    return list(D.values())


for line,M in zip(lines[2:],(16,32),strict=True):
    m,t,z=map(int,line.split())
    assert M==m
    H=0
    for a in range(1,5):
        g=0
        for k in range(a,5):
            paths=sum(max(0,1-F(4*u*u,M)) for u in bfs(k,a))
            g+=comb(4-a,k-a)*2**(k-a)*weight(k)*paths
        H+=comb(3,a-1)*2**(a-1)*(g/(d-all_self))**2
    assert 0<F(t,10**10)<H and F(t,10**10)*exp_lo(F(z,10**6))>1
print('all mobile endpoint classes and exponential margins verified')
# LAW-0195 relative entropy budget per corner. Fine plaquette count
# per site is asymptotically 96, or <= 192 on sufficiently large boxes.
for t,u in ((8,F(143,100)),(16,F(179,100))):
    terms=[(F(t,2)**j/factorial(j))**2 for j in range(81)]
    assert sum(terms[:-1])+2*terms[-1] < exp_lo(t-F(1,2)-u)
    assert 512*F(133,1000)+384*F(1,1000)<48*u
print('strict nonzero Wilson coefficient at both matched readings')
# Bound the supports of both detectors at any lattice parity. All
# corner-to-center paths stay within sup distance one of the corner.
for offsets in product(range(2),repeat=3):
    counts=[]
    for t0 in [0,1]:
        vertices=[(t0,offsets[0]+a,offsets[1]+b,offsets[2])
                  for a,b in product((0,1),repeat=2)]
        counts.append(sum(any(max(abs(s-t) for s,t in zip(pt,v))<=1 for v in vertices)
                          for pt in product(range(-2,6,2),repeat=4)))
    assert counts[0]<=8 and counts[1]<=16
p,q=512*8,512*16
assert exp_hi(F(1))<4 and hi<4 and lo>F(302,100)
assert 2000<2**11 and p<=2**12
loss=2*(72*17+4*17)+2*(p+q)+1+4*11
err=2+2*24*17-2*15000
norm=2*24*17+(12+2*15000)*p
assert loss==27205 and err<-(loss+1) and 2*(loss+1+norm)<246000000
print('explicit odd detector exponent verified for eight parities')
