from flint import arb as A,acb as C,ctx
from functools import lru_cache
import csv
ctx.prec=188
def tick(x):return int((x*10**11).floor().unique_fmpz())
def enc(x):return [int((x.lower()*10**10).floor().unique_fmpz()),int((x.upper()*10**10).ceil().unique_fmpz())]
@lru_cache(None)
def loop(p):
 p=A(p);e=(1+p*p).sqrt()
 def f(c,ana):
  x=p*c;u=e*e-x*x
  def part(y):
   l=(u+y*y).sqrt(analytic=ana);b=l+y
   return (1-x*x+u/2)*b.log(analytic=ana)-2*x*l-x/b+u*u/(4*b*b)
  return part(2-x)-part(-x)
 v=C.integral(f,-1,1,rel_tol=1e-27,abs_tol=1e-26)
 assert v.imag.contains(0)
 return v.real/(64*A.pi()**2*e)
def values(p):
 e=(1+A(p)*p).sqrt()
 d=loop(p)-loop(0)/e
 if not p:
  assert d.contains(0)
  return e,A(0)
 return e,d
print('P, one body base & shift at P, pair base & shift at P, one/pair invariant slopes, lower ticks 1e-11')
for P in (0,1,2,3,4,8,16,32):
 e,d=values(P);t,w=values(P/2)
 if P:assert d>0 and w>0
 print(P,*map(tick,[e,d,2*t,2*w,2*e*d,8*t*w]))
def old(i,j):return (A(int(i))/10**9).union(A(int(j))/10**9)
obs={}
for r in csv.DictReader(open('pair.csv')):
 if r['n']=='10' and (r['rule'],r['L']) in [('pole','0'),('joint','0.5')]:
  obs[int(r['P']),int(r['m100']),r['rule']]=old(r['slope0'],r['slope1'])
for r in map(str.split,open('combined.log')):
 if r[0]=='score' and r[1]=='10':
  P=int(r[3]);obs[P,int(r[5]),'full'+r[4]]=old(*r[6:8])
  t,w=values(P/2)
  assert old(*r[8:10]).contains(2*t+2*w)
assert len(obs)==24
print('P m rule, predicted slope, observed slope, implied pole energy slope, relative miss. pairs of ticks 1e-10. final = within 10%')
for (P,tag,name),s in sorted(obs.items()):
 T,W=values(P/2);T*=2;W=W*2 if name.startswith('full') else A(0)
 d=T-(P*P+(A(tag)/100)**2).sqrt()
 pred=W/d
 pole=W-d*s
 miss=abs(pred-s)/s
 assert not pole.contains(0)
 assert miss>A('.1') or miss<A('.1')
 print(P,tag,name,*[k for v in [pred,s,pole,miss] for k in enc(v)],int(miss<A('.1')))
