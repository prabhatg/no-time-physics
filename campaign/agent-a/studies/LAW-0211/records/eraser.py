import risk as r
from flint import arb as A
p=A(1)/4
print('minimum memory per independent mark bit',(-(1-p)*(1-p).log()-p*p.log())/A(2).log())
P,R,Q=r.P,r.R,r.Q
for eta in [A(0),A(7)/8,A(63)/64,A(1)]:
 v=(1+eta)/2
 print('eta, recovered visibility',eta.str(10),v.str(10))
 r.P,r.R,r.Q=[(1+(2*x-1)*v)/2 for x in (P,R,Q)]
 for m in [199,150]:
  G=[r.one(q['s'],q['w'],q['positive']+q['negative']) for q in r.rows('echo.csv') if q['window'] and r.group(q)=='b64' and q['mass']==m]
  assert len(G)==32
  T,B,J=r.challenge(G)
  assert J<A('.9') or J>A('.9')
  print(m,*[x.str(12) for x in [T,B,J]],'pass',int(J>A('.9')),flush=True)
