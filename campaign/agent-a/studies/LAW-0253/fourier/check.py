from flint import arb,ctx
from fractions import Fraction as Q
import z3 as z
import re

a,b,t,k,d,v,g,r=z.Reals('a b t k d v g r')
def test(label,expected,*facts):
 s=z.SolverFor('QF_NRA');s.add(*facts);q=s.check()
 assert q==expected
 print(label,q)
U=z.unsat;S=z.sat
test('mixing norm bound',U,k>=0,(k*(d*d-v*v))**2>(k*(d*d+v*v))**2)
test('phase-locked growth without drive',S,k>0,d*d+v*v==1,k*(d*d-v*v)>0)
test('phase-locked loss without drive',S,k>0,d*d+v*v==1,k*(d*d-v*v)<0)
test('unit phasor split upper bound',U,a*a+b*b==1,r>=0,r<=1,(r*a+1-r)**2+(r*b)**2>1)
test('positive unequal pulse split reaches target',S,r>0,r<1,((1+r)/2-(1-r)/2)**2*48600000000==1)
test('opposite phases zero average and unequal duration variances',S,a+b==1,a==b,t>0,a*t-b*t==0,a*t*t+b*t*t!=a*9*t*t+b*9*t*t)
test('entropy normalizer',U,t>0,b>0,4*b>g,(4*b-g)/(3*t)<=0)
test('comoving norm derivative identity',U,2*k*t*t*(d*d+v*v)+2*t*t*(d*(v-g)+v*(-d-2*k*v))!=2*t*t*(k*(d*d-v*v)-d*g))

printed={'.01':'4.86e10','2':'3.56e9','4':'2.72e7','6':'1.18e5','8':'401','10':'1.20','12':'.0033'}
raw={Q(w):c for w,c in re.findall(r'w=\s*([0-9.]+)\s+relic/target=([0-9.e+-]+)',open('b.log').read())}
assert len(raw)==11
def factor(w):
 z=arb.pi()*arb(w)/2
 return (z/z.sinh())**2
for ctx.prec in [128,192]:
 print('Arb bits',ctx.prec,'W, flat power, C_print/C_flat-1, C_rerun/C_flat-1')
 for w,val in printed.items():
  f=factor(w)
  err=arb(val)/(arb('4.86e10')*f)-1
  rr=arb(raw[Q(w)])/(arb(raw[Q('.01')])*f)-1
  print(w,*[x.str(13) for x in (f,err,rr)])
  assert abs(err)<arb('.14') and abs(rr)<arb('.14')
  if w=='12':assert rr>arb('.1')
 # positive root enclosed at 1e-15 width
 D=10**15
 for th in ['1.01','1','.99']:
  l=8*D;h=12*D
  def diff(q):return arb('4.86e10')*factor(arb(q)/D)-arb(th)
  while h-l>1:
   m=(l+h)//2
   if diff(m)>0:l=m
   else:h=m
  assert diff(l)>0 and diff(h)<0
  print('flat level',th,'between',l,h,'/1e15')
 z0=arb.pi()*arb('10.06')/2
 print('flat dlnC/dlnW',(2*(1-z0*z0.cosh()/z0.sinh())).str(14))
 print('phase cycles',(arb('10.06')/(2*arb.pi())).str(14),'H w',(arb('10.06')*1500**2/(arb(3).sqrt()*arb('2.435e18')*arb('5e-12'))).str(14))
 print('two impulsive weights first',((1+1/arb('4.86e10').sqrt())/2).str(14))

rows=[l.split() for l in open('scores.log').readlines()[1:]]
def f(x):return '%.9g'%float(x)
def report(*args):print(' '.join(x if isinstance(x,str) else f(x) for x in args))
for name in ['ideal','base','plus','minus','wide']:
 data=[list(map(Q,row[1:])) for row in rows if row[0]==name]
 assert min(y[5] for y in data)>170
 assert max(y[6] for y in data)<80
 grid={y[0]:y[4] for y in data if y[1]==Q('.2')}
 assert len(grid)==405
 launch={y[0]:y[4] for y in data if y[3]!=3000 and y[2]!=22}
 early={y[0]:y[4] for y in data if y[3]!=3000 and y[2]==22}
 fine={(y[0],y[1]):y[4] for y in data if y[3]==3000 and y[1]<Q('.2')}
 drift=max(abs(q-grid[w])/(1+q) for (w,u),q in fine.items())
 assert drift<Q('.001')
 if name=='ideal':
  for w in printed: assert abs(launch[Q(w)]/Q(raw[Q(w)])-1)<Q('.0001')
 xs=[Q(i,100) for i in range(800,1201)]
 w=Q('10.06');e=Q('.01')
 report(name,'C10.06',grid[w],'Cmin',min(map(grid.get,xs)),'slope ln/ln',w*(grid[w+e]-grid[w-e])/(2*e*grid[w]),'refine',drift,'launch',max(abs(launch[q]-early[q])/(1+early[q]) for q in launch),'stop',max(abs(early[q]-grid[q])/(1+grid[q]) for q in launch))
 band=0
 for x,y in zip(xs,xs[1:]):
  a,b=grid[x],grid[y]
  if (a-1)*(b-1)<0:
   report('bracket',x,y,'C',a,b,'linear',x+(y-x)*(1-a)/(b-a),'slope',((b-a)/(y-x)))
   for u in (x,y):assert (grid[u]-1)*(fine[u,Q('.1')]-1)>0
  assert a!=b
  p,q=sorted([x+(y-x)*(s-a)/(b-a) for s in [Q('.99'),Q('1.01')]])
  if max(x,p)<min(y,q):band+=min(y,q)-max(x,p)
 report('1% PL width',band,'fraction',band/4)
print('rows',len(rows))
print('secondary vacuum bath cross C')
for row in rows:
 w,dt,start,stop,c,Tp,T,p,v,F,b,h,N,n,pf,vf=map(Q,row[1:])
 j=1-p/2-3*F/4
 assert 4*j>9*h*h
 if w not in (Q('10.06'),12) or dt!=Q('.05'): continue
 def form(x,y):
  return (j*x*x+y*y+3*h*x*y)*3*T/(4*(4*b-F)*Q('0.4374643e-9'))
 vac,thermal=form(p-pf,v-vf),form(pf,vf)
 cross=form(p,v)-vac-thermal
 assert abs(vac+thermal+cross-c)<Q('1e-10')
 report(row[0],w,vac,thermal,cross,c)
