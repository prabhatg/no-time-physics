from flint import arb as A,ctx
from itertools import combinations
ctx.prec=220
m=[(A(1)/4,A(1)),(A(1),A(1)/16)]
W=sum(w for t,w in m)
qs=[A(0),A(1)/16,A(1)/4,A(1),A(4),A(16)]
def D(q):return sum(w/(t+q) for t,w in m)
def T(q,r):return sum(w/((q+t)*(r+t)) for t,w in m)
def cut(q,b):return sum(w*((b-t)/(b+q)).sqrt()**5/(q+t) for t,w in m)
def tick(v):
 n=int((v*10**12+A('.5')).mid().floor().unique_fmpz())
 assert abs(v*10**12-n)<1
 return n
print('units 1e-12 absolute accuracy, gap maxD oldD newD maxA oldA newA')
for gap in [2,4,8,16,32,64]:
 b=A(gap**2)
 vals=[[] for _ in range(6)]
 for q in qs:
  err=(D(q)-cut(q,b))/D(q)
  new=5*W/(2*(b+q)*D(q));old=5*W/(2*b*D(q))
  assert 0<err<new and (q==0 or new<old)
  for row,v in zip(vals,[err,old,new]):row.append(v)
 for q,r in combinations(qs,2):
  a=T(q,r)
  err=1-(cut(q,b)-cut(r,b))/((r-q)*a)
  new=35*W/(8*(b+q)*(b+r)*a)
  old=35*W/(8*b*b*a)
  assert 0<err<new<old
  for row,v in zip(vals[3:],[err,old,new]):row.append(v)
 print(gap,*[tick(max(l)) for l in vals])
print('Q R minimal shift full inferred rival')
for q,r in [(A(1)/4,A(1)),(A(1),A(4))]:
 a=T(q,r)
 K=q+r
 J=2*q*r/K
 minimal=J*a
 delta=J*K*K/1024
 observed=minimal+delta
 inferred=(observed-minimal)/(J*K*K)
 assert abs(inferred-1/A(1024))<A('1e-55')
 rival=observed+J*K*K*(K-A(5)/4)/4096
 if q==1:assert abs(rival/observed-1)>A('.01')
 else:assert rival.overlaps(observed)
 print(float(q),float(r),*map(tick,[minimal,delta,observed,inferred,rival]))
