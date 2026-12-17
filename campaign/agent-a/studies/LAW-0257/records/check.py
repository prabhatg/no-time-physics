import z3 as z
from flint import arb as A,ctx
from itertools import combinations,product
from fractions import Fraction as F
A0=(0,1,4,6)
B0=(0,1,3,7)
def bits(S,r=0,h=1):
 return tuple(int((h*(j-r))%12 in S) for j in range(12))
def counts(w):
 return tuple(sum(w[i]*w[(i+j)%12] for i in range(12)) for j in range(12))
def triples(w):
 return tuple(sum(w[i]*w[(i+j)%12]*w[(i+3)%12] for i in range(12)) for j in (1,2))
def radius(w,sign):
 q=[j for j,x in enumerate(w) if x]
 length=lambda start,end:sum((1+sign*(-1)**i*F(3,400))/12 for i in range(start,end))
 return min(length(t[0],t[-1])/2 for v in combinations(q,3) for j in range(3) for t in [v[j:]+tuple(x+12 for x in v[:j])])
def query(name,rules,expect=z.unsat):
 s=z.SolverFor("QF_NRA");s.add(*rules);r=s.check()
 print(name,r)
 assert r==expect
 if r==z.sat:print(s.model())
x,y,a,b,u,l,t,s=z.Reals('x y a b u l t s')
def near(x,y,d):return z.And(x-y<=d,y-x<=d)
query('speed_support',[a>=.98,a<=1.02,a*x==1,z.Not(near(x,1,.02041))])
query('finite_monitor',[a==1.02,b==.98,a*x==1,b*y==1,near(t,x,.005),near(t,y,.005)])
query('order_only_ambiguity',[x==1.0025,y==.9975,a*x==1,b*y==1,x>1,y<1],z.sat)
query('clock_ambiguity',[x==1.0025,y==.9975,near(a,1,.003),near(b,1,.003),a*x==b*y],z.sat)
d=F(1,2000)+F(164,1000*4*32)
for sign in (-1,1):
 actual=1+sign*F(1,400)
 query('dense_gate_'+str(sign),[near(x,actual,d),near(s,1,.0002),u*s==x,near(t,u,.0002),(t-1)*sign<=0])
query('coarser_ambiguity',[near(x,.9975,F(1,2000)+F(164,1000*4*16)),x>=1],z.sat)
query('scan_retiming',[a>0,b>0,u*b==a,x==u*b,x!=a])
for precision in (128,192):
 ctx.prec=precision
 e=A('.02');omega=A.pi()
 gap=3*e/8/24
 unit=2*omega*10
 time=unit*gap
 print('bits',precision,'T0 ps',unit.str(12),'one-sided delay ps',time.str(12),'one-sided length nm',(2*omega*1000*gap).str(12))
 assert time>A('.01963') and time<A('.01964')
 for M in (2,4,32):
  D=4*omega*M*e*3*A(3).sqrt()/16
  print('samplers',M,'Lipschitz',D.str(10))
  assert (D<A('.164') if M==2 else D>A('.164'))
 D=A('.0005')+A('.164')/128
 print('32-node radius estimate tolerance',D.str(9))
 assert ((1+3*e/8/3-D)/A('1.0002')-A('.0002'))>1
 assert ((1-3*e/8/3+D)/A('.9998')+A('.0002'))<1
for flag,S in enumerate((A0,B0)):
 for h,r in product([1,-1],range(12)):
  w=bits(S,r,h)
  assert counts(w)==counts(bits(A0))
  assert sum(triples(w))==flag
  assert (flag==0 and min(radius(w,i) for i in [-1,1])>F(1,8)) or (flag==1 and sorted(radius(w,i) for i in [-1,1])==[F(399,3200),F(401,3200)])
  for erase in range(12):
   recovered=list(w);recovered[erase]=4-(sum(w)-w[erase])
   assert sum(triples(recovered))==flag
  print('case',flag,h,r,''.join(map(str,w)),*triples(w),radius(w,-1),radius(w,1))
best=min((sum(x!=y for x,y in zip(bits(A0),bits(B0,r,h))),h,r) for h,r in product([1,-1],range(12)))
print('pair counts',counts(bits(A0)),'closest Hamming, direction, rotation',best)
assert best[0]==2
print('A',bits(A0),'B shifted',bits(B0,best[2],best[1]))
print('adversarial explicit reading and independent dense bounds')
for M in (32,64):
 for sign in (-1,1):
  a0=1+sign*F(1,400)
  tol=F(1,2000)+F(164,1000*4*M)
  query(f'sensor_budget_{M}_{sign}',[near(x,a0,F(1,2000)),near(y,x,tol),near(s,1,.0002),u*s==y,near(t,u,.0002),(t-1)*sign<=0],z.sat if M==32 else z.unsat)
for h in (-1,1):
 a0=1+h*F(1,400)
 query(f'angular_exact_{h}',[near(x,a0,.0005),near(s,1,.0002),u*s==x,near(t,u,.0002),(t-1)*h<=0])
# Changing schedule with a single missing state generation marker
a0,b0=bits(A0),bits(B0,1,-1)
print('changed slots', [i for i in range(12) if a0[i]!=b0[i]])
# A live four-source word observed at distinct instants can be any requested word.
for truth,rival in [(A0,B0),(B0,A0)]:
 shifts=[next(r for r in range(12) if bits(truth,r)[i]==bits(rival)[i]) for i in range(12)]
 assert tuple(bits(truth,r)[i] for i,r in enumerate(shifts))==bits(rival)
 print('asynchronous',truth,'looks like',rival,'via',*shifts)
