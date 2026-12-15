"""Independent checks of proposal bounds with rational arithmetic."""
from fractions import Fraction as Q
import math,itertools
from collections import deque

def expfloor(x,n=60):
 return sum(x**j/math.factorial(j) for j in range(n+1))

def weights(k):
 return Q(1,54*2**k*math.factorial(k)**2)

def area(x,y):
 # Exhaustive adjacent-transposition distance from the zero-area pairs.
 return dist[x,y]
def make_graph(k):
 global dist
 dist={}
 q=deque()
 for p in itertools.permutations(range(1,k)):
  a=(0,)+p
  q.append((a,a))
  dist[(a,a)]=0
 while q:
  x,y=q.popleft()
  for i in range(k-1):
   swap=lambda z:z[:i]+(z[i+1],z[i])+z[i+2:]
   for a in ((swap(x),y),(x,swap(y))):
    if a not in dist:
     dist[a]=dist[x,y]+1
     q.append(a)
 assert len(dist)==math.factorial(k)**2
d=Q(151,100)
assert sum(weights(k)*math.factorial(k)*2**k*math.comb(4,k) for k in range(5))==Q(1,54)*sum(Q(math.comb(4,k),math.factorial(k)) for k in range(5))
rail=sum(weights(k)*math.factorial(k-1)*2**k*math.factorial(k)*math.comb(3,k-1)*2**(k-1) for k in range(1,5))
print('single outgoing half link mass',rail)
assert rail==Q(5,27)
# Upper/lower pressure endpoints with original disk entropy budget. I1/I0 upper probe.
for M in (16,32):
 B=M//2+1
 terms=[(Q(B,2)**j/math.factorial(j))**2 for j in range(81)]
 assert sum(terms[j]*Q(B,2*(j+1)) for j in range(80)) > Q(M-1,M)*(sum(terms[:80])+2*terms[80])
print('Bessel caps certified')
# n^(-3/2) line return dominates the full line through the origin.
assert Q(2,3)*(1+Q(3,2))<2 and Q(2,3)*(1+Q(2,4))<=1
# The central probability bound uses the recurrence in the parent and smt.py.
assert Q(22,27)<Q(40,49)
# Charge floor uses q=1.01u.
Nset=(1,8,32,64,128,256)
for line,(M,N) in zip(open('table.txt'),list(itertools.product((16,32),Nset))+[(32,320)],strict=True):
 a,b,gain,up,low,charged=map(int,line.split())
 assert (a,b)==(M,N)
 D=d
 val=0
 for k in range(5):
  D-=weights(k)*math.comb(4,k)*2**k*math.factorial(k)
  if k:
   make_graph(k)
   val+=weights(k)*math.comb(3,k-1)*2**(k-1)*sum(max(Q(0),1-Q(4*cost**2,M)) for cost in dist.values())
 z=Q(gain,10**8)
 assert 0<z<val/D and z*expfloor(Q(up,10**5))>1
 assert Q(1,108*d)*expfloor(Q(51,10))>1
 B=M//2+1
 h=1/(6*B+4*N*rail+1)
 # cosh h-1 <= h²/2 /(1-h²/12)
 v=h*h/2/(1-h*h/12)
 assert 4*rail*v<1 and h-6*B*v-4*N*rail*v/(1-4*rail*v)>Q(low,10**6)>0
 s=Q(charged,2*10**6)
 sh=s/(1-s*s/6)
 u=(1-100*sh**2)/Q(101,100)
 assert 0<u<1
 if N==1:assert u>Q(4,5)
 else:assert u**4>1/Q(N)+Q(3,20000)
print('thirteen per-rail lower work, screening and charged inequalities')
def ret(j):
 return Q(sum(math.comb(j,2*h)*math.comb(2*h,h)*4**(j-2*h) for h in range(j//2+1)),6**j)
R=Q(150,151)*sum(Q(math.comb(4,h),81*math.factorial(h)) for h in range(5))
P=sum(ret(j)**4/j*(1+Q(150,152)**j)/2 for j in range(1,51))+Q(1,8*50**2)
assert Q(1,2*150*152)<Q(1,45000)
b=P+Q(1,45000)-sum(R**i/i for i in range(1,5))
assert b<Q(133,1000)
for n,t,v in [(256,8,Q(143,100)),(320,16,Q(179,100))]:
 series=[(Q(t,2)**j/math.factorial(j))**2 for j in range(81)]
 assert sum(series[:-1])+2*series[-1]<expfloor(t-Q(1,2)-v)
 assert 2*n*Q(133,1000) < 48*v
 assert 2+5+2*n*Q(133,1000)/96<8
assert 2*256*b>48*Q(31,32)**2
print('entropy endpoint tests for 256 both, 320 finer only. Quadratic cost fails at 256.')
# Post-plan check at R>=2. Opposite kicks on disjoint rails.
for row in open('table.txt'):
 a,n,_,_,low,_=map(int,row.split())
 B=a//2+1
 h=1/(6*B+4*n*rail+1)
 v=h*h/2/(1-h*h/12)
 assert 8*rail*v<1 and 2*h-12*B*v-8*n*rail*v/(1-8*rail*v)>Q(2*low,10**6)
print('post-plan simultaneous tilt doubles every listed lower bound at R>=2')
