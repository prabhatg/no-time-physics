from flint import ctx,arb as A
import csv,sys,numpy as np
ctx.prec=180
def rows(f):
 with open(f) as c:return [dict((k,v if k=='mode' else int(v)) for k,v in row.items()) for row in csv.DictReader(c)]
def group(q):
 return 'b'+str(q['b']) if q['b'] else q['mode']+('256' if q['r'] else '8')
L=A('.24')
rt=A(2).sqrt()
jitter=(L/2).sin()**2/(L/2)**2
def spatial(l):return (5*l).cos()*(l/2).sin()**2/(l/2)**2
def model(t,h):
 gain=A('1.2') if h==4 else A(1)
 v=A('.5') if h in [1,3] else A(1)
 return [(t/3000,v),(gain*t/(3000*rt),v),(gain*5*L,v*jitter)]
def obs(x,y):
 if y==0:return None
 return A(2*x-y)/y
def angle(x,y,u,v,split):
 a=obs(x,y)
 if a is None:return None
 if not split:return a.acos()
 b=obs(u,v)
 if b is None or b<0 or (a==0 and b==0):return None
 return A.atan2(b,a)
def score(z):
 assert z>A('1.1') or z<A('.9') or A('.9')<z<A('1.1')
 return int(A('.9')<z<A('1.1'))
def run(q,h):
 args=[211,q['key'],q['mass'],q['window']]
 rng=np.random.default_rng(args+([h] if h else []))
 t=A(2).log()/A('.00011638') if q['window'] else A('.96')
 n=[q['s'],q['w'],q['positive']+q['negative']]
 out=[];angles=[]
 split=h in (2,3)
 for N,(a,v) in zip(n,model(t,h)):
  j=N//2 if split else 0
  i=N-j
  c=int(rng.binomial(i,float((1+v*a.cos())/2)))
  s=int(rng.binomial(j,float((1+v*a.sin())/2))) if split else 0
  angles.append(angle(c,i,s,j,split))
  out.extend([c,s])
 T=B=-1
 a,b,g=angles
 if a is not None and b is not None and a>0:T=score(rt*b/a)
 if not split:
  val=obs(out[4],n[2])
  if val is not None and val>=0:
   assert abs(val-spatial(L*A('.9')))>0 and abs(val-spatial(L*A('1.1')))>0
   B=int(spatial(L*A('1.1'))<val<spatial(L*A('.9')))
 else:
  if g is not None and 2*out[4]>=n[2]-n[2]//2:B=score(g/(5*L))
 return out+[T,B]
if __name__=='__main__':
 out=csv.writer(sys.stdout,lineterminator='\n')
 out.writerow(['key','mass','window']+[u+str(h) for h in range(5) for u in 'ci si cj sj ck sk t l'.split()])
 for q in rows('echo.csv'):
  out.writerow([q[k] for k in ['key','mass','window']]+sum([run(q,h) for h in range(5)],[]))
