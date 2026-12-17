import csv,sys
from flint import arb as A, ctx
import numpy as np
ctx.prec=180
P=2**31-1
root=A(2).sqrt()
def rows(name):
 with open(name) as fp:
  return [{k:v if k=='mode' else int(v) for k,v in row.items()} for row in csv.DictReader(fp)]
def group(r):
 return 'b'+str(r['b']) if r['b'] else r['mode']+('256' if r['r'] else '8')
def parameters(long):
 t=A(2).log()/A('.00011638') if long else A('.96')
 # (interval, SI-free spectral spacings, full packet width)
 for j,(x,a,b,w) in enumerate([(t,A(1)/3000,A(1)/3750,0),(t/root,A(1)/3000,A(1)/3750,0),
                              (A('.18'),5,4,1),(A('.24'),5,4,1)]):
  g=A(6)/5 if j%2 else A(1)
  v=((x/2).sin()/(x/2))**2 if w else A(1)
  for gap in [a*g,b/g]:
   phase=gap*x
   assert 0<phase<A.pi()
   for z in (phase.cos(),phase.sin()):
    p=(1+v*z)/2
    m=int((p*P+A('.5')).floor().unique_fmpz())
    assert abs(p-A(m)/P)<A('.5')/P
    yield m
params=[list(parameters(k)) for k in (0,1)]
def sizes(r):
 k=r['positive']+r['negative']
 return [n for w in (r['s'],r['w'],k,k) for _ in range(2) for n in (w-w//2,w//2)]
def draw(r,h):
 rng=np.random.default_rng([212,r['key'],r['mass'],r['window'],h])
 for n,m in zip(sizes(r),params[r['window']]):
  assert 0<=n<P
  if h:
   a,b=rng.integers(P,size=2)
   yield int(np.count_nonzero((a+np.arange(n,dtype=np.int64)*b)%P<m))
  else:yield int(rng.binomial(n,m/P))
def angle(c,s,n,k):
 if n*k==0:return
 x,y=2*c-n,2*s-k
 if y<0 or (y==0 and x>=0):return
 if y==0:return A.pi()
 return A.atan2(A(y*n),A(x*k))
def score(x):
 if x is None:return -1
 lo,hi=A(9)/10,A(11)/10
 assert x<lo or x>hi or lo<x<hi
 return int(lo<x<hi)
def ratios(r,v):
 counts=sizes(r)
 a=[angle(*v[i:i+2],*counts[i:i+2]) for i in range(0,16,2)]
 for i,truth in [(0,1/root),(4,A(4)/3)]:
  p,q,u,v=a[i:i+4]
  raw=u/p/truth if p is not None and u is not None else None
  both=(u*v/(p*q)).sqrt()/truth if None not in (p,q,u,v) else None
  yield score(raw)
  yield score(both)
  yield score(5*both/4 if both is not None else None)
if __name__=='__main__':
 out=csv.writer(sys.stdout,lineterminator='\n')
 out.writerow(['key','mass','window','h']+[f'x{i}' for i in range(16)]+['rawT','T','hiddenT','rawL','L','hiddenL'])
 for r in rows('echo.csv'):
  for h in (0,1):
   v=list(draw(r,h))
   out.writerow([r[k] for k in ['key','mass','window']]+[h]+v+list(ratios(r,v)))
