from panel import A,P,params,rows,sizes,group
from collections import defaultdict
from fractions import Fraction as F
import sympy as S,z3 as z
from itertools import product
from math import log2

def test(tag,*args,sat=False):
 m=z.SolverFor('QF_NRA')
 m.add(*args)
 r=m.check()
 assert r==(z.sat if sat else z.unsat)
 print(tag,r)
a,b,g,h,x,y,c,d,r,u,v,w=z.Reals('a b g h x y c d r u v w')
test('reciprocal transfer',g*h==1,(a*g*x)*(b*h*x)*r*r!=(a*r)*(b*r)*x*x)
test('gain product necessary',a>0,b>0,x>0,r>0,g*h!=1,(a*g*x)*(b*h*x)*r*r==(a*r)*(b*r)*x*x)
test('same gains from common disturbance',a==5,b==4,g==z.Q(6,5),g*h==1,x==z.Q(6,25),
     5*y==4*x,4*c==5*g,4*d==5*h,4*w==5,
     a*c*y==a*g*x,b*d*y==b*h*x,w*y==x,11*y<9*x,sat=True)
test('no 10 percent overlap',x>0,5*y==4*x,9*x<=10*u,10*u<=11*y)
test('dual randomized guarantee',c>=0,d>=0,c+d<=1,2*c>1,2*d>1)
test('1 percent product error still passes',g>0,h>0,100*g*h>=99,100*g*h<=101,u>0,u*u==g*h,z.Or(10*u<9,10*u>11))
assert S.isprime(P)
for p in [3,5,7,11,13,17,19,23]:
 for m in range(1,(p+1)//2):
  hits=[tuple(int((a+j*b)%p<m) for j in range(3)) for a,b in product(range(p),repeat=2)]
  assert all(sum(h[i]*h[j] for h in hits)==m*m for i,j in [(0,1),(1,2),(0,2)])
  assert sum(x*y*z for x,y,z in hits)==(m*m+1)//2
m=params[1][0]
assert 0<m<P//2
p=F(m,P)
q=F((m*m+1)//2,P**2)
print('long rest A cosine threshold',m,'positive %.10f triple iid %.10f affine %.10f'%(p,p**3,q))
print('m short,long',params)
ref=rows('echo.csv')
data=rows('shots.csv')
assert len(data)==2*len(ref)
stats=defaultdict(lambda:[0]*12)
for i,base in enumerate(ref):
 for h in range(2):
  d=data[2*i+h]
  assert h==d['h'] and all(base[k]==d[k] for k in ['key','mass','window'])
  # independent quadrant reconstruction by acos with normalized vector
  phases=[]
  nn=sizes(base)
  for j in range(0,16,2):
   n,k=nn[j:j+2]
   c,s=d[f'x{j}'],d[f'x{j+1}']
   assert 0<=c<=n and 0<=s<=k
   x,y=(2*c-n)*k,(2*s-k)*n
   if y==0 and x<0:phases.append(A.pi())
   elif y<=0:phases.append(None)
   else:phases.append((A(x)/A(x*x+y*y).sqrt()).acos())
  for j,target,ch in [(0,A(1)/2,'T'),(4,A(16)/9,'L')]:
   for name,scale in [('raw',1),('',1),('hidden',A(16)/25)]:
    p,q,u,v=phases[j:j+4]
    if name=='raw':q,v=p,u
    expected=-1
    if None not in (p,q,u,v):
     lo,hi=A('.81')*target*scale*p*q,A('1.21')*target*scale*p*q
     assert u*v<lo or hi<u*v or lo<u*v<hi
     expected=int(lo<u*v<hi)
    assert d[name+ch]==expected
  got=[d[k] for k in 'rawT rawL T L hiddenT hiddenL'.split()]
  val=[1]+[int(x==1) for x in got]+[int(min(got[j:j+2])==1) for j in (0,2,4)]+[int(x==-1) for x in got[2:4]]
  k=(base['window'],base['mass'],group(base),h)
  stats[k]=[a+b for a,b in zip(stats[k],val)]
print('window mass group h N rawT rawL T L hiddenT hiddenL rawJoint joint hiddenJoint blankT blankL')
for k,v in sorted(stats.items()):print(*k,*v)
def entropy(n,m):
 p=A(m)/P
 return -n*(p*p.log()+(1-p)*(1-p).log())/A(2).log()
for mass in [199,150]:
 panel=[r for r in ref if r['window'] and r['mass']==mass and r['b']==64]
 assert len(panel)==32
 nt,nl=[sum(a*r[k] for r in panel for k in keys) for a,keys in [(2,'SM'),(4,'R')]]
 n=[sum(sizes(r)[i] for r in panel) for i in range(16)]
 iid=sum(entropy(k,m) for k,m in zip(n,params[1]))
 print('long b64 mass',mass,'clock pair attempts',nt,'arm pair attempts',nl,'accepted',sum(n),'independent bits floor',iid.floor().unique_fmpz(),'affine upper bound',len(n)*len(panel)*62)
 print('eligible rest A triples',sum(sizes(r)[0]>=3 for r in panel))
