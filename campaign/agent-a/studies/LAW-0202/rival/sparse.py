from model import *
from flint import fmpq as F,fmpq_mat
from math import comb
from hashlib import sha256
times=[0,1,2,4,8,16,32,64,128]
nodes=[F(i,10000) for i in [10000,9940,9737,9314,8499,7019,4617,1621]]+[F(1,10**6)]
y=F(1019,1000)
C=fmpq_mat([[z**t for z in nodes] for t in times])
c=C.solve(fmpq_mat([[y**t] for t in times]))
a=[c[i,0] for i in range(9)]
assert all((-1)**i*b>0 for i,b in enumerate(a))
Z=sum(a[::2])
w=1/Z
assert F(1,100)<w<1 and a[0]*w>F(1,100)
for t in times:
 assert sum(b*z**t for b,z in zip(a,nodes))==y**t
 print('match',t,'exact')
print('B light weight',*ticks(A(w)),'A light weight',*ticks(A(w*a[0])))
print('rational witness sha256',sha256(str(a).encode()).hexdigest())
E=A(5).sqrt()-A(y).log()
v=(E**2-1).sqrt()/2
assert v<A('.99')
print('energy speed',*ticks(E),*ticks(v))
for n in [3,5,6,7,9,24,48,96,192,256,512]:
 ratio=A(y)**n+sum(A(-b)*A(x)**n for b,x in zip(a[1::2],nodes[1::2]))
 ratio/=sum(A(b)*A(x)**n for b,x in zip(a[::2],nodes[::2]))
 print('extra time ratio',n,*ticks(ratio))
# Rational dual. Recursive de Casteljau bisection gives Bernstein coefficient enclosures.
b=C.transpose().solve(fmpq_mat([[(-1)**i] for i in range(9)]))
p=[b[i,0] for i in range(9)]
def pol(x):return sum(v*x**t for v,t in zip(p,times))
assert [pol(x) for x in nodes]==[(-1)**i for i in range(9)]
def bern(i):
 return sum(v*F(comb(i,t),comb(128,t)) for t,v in zip(times,p) if i>=t)
K=F(1002,1000)
def certify(r,depth=0):
 if max(map(abs,r))<=K: return 1
 assert abs(r[0])<=K and abs(r[-1])<=K and depth<32
 L=[];R=[]
 while len(r)>0:
  L.append(r[0]);R.append(r[-1])
  r=[(a+b)/2 for a,b in zip(r,r[1:])]
 return certify(L,depth+1)+certify(R[::-1],depth+1)
print('Bernstein panels',certify([bern(i) for i in range(129)]))
upper=2*K/(pol(y)+K)
print('upper',*ticks(A(upper)),'factor',*ticks(A(upper/w)))
# Positive coefficients about 1 remove any restriction on still slower levels.
shifted=[sum(v*comb(t,k) for v,t in zip(p,times) if t>=k) for k in range(129)]
assert shifted[0]==1 and min(shifted)>0 and pol(y)>K
print('shifted coefficients positive',len(shifted))
# Ideal sparse Bernoulli detector using t=3.
for R in [0,1]:
 n=3
 factor=(-n*(A(5).sqrt()+R)).exp()*w
 u=factor*sum(A(b)*A(x)**n for b,x in zip(a[::2],nodes[::2]))
 v=factor*(A(y)**n+sum(A(-b)*A(x)**n for b,x in zip(a[1::2],nodes[1::2])))
 h0=(u*v).sqrt()+((1-u)*(1-v)).sqrt()
 lo=int((A('.19').log()/(2*h0.log())).ceil().unique_fmpz())
 hi=int((A('.05').log()/h0.log()).ceil().unique_fmpz())
 assert h0**(2*(lo-1))>A('.19') and h0**hi<A('.05')
 print('sparse trials',R,*ticks(u,10**18),*ticks(v,10**18),lo,hi)
