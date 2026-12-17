from flint import arb as A,ctx
from pathlib import Path
import z3 as z,numpy as np
def rows(name):
 return [s.split() for s in Path(name+'.log').read_text().splitlines()[1:]]
def test(name,rules,result=z.unsat):
 s=z.SolverFor('QF_NRA');s.add(*rules);r=s.check();print(name,r)
 assert r==result
 if r==z.sat:print(s.model())
e,n,d,q,t,x,y,b,f,p=z.Reals('e n d q t x y b f p')
test('acceleration',[e>0,4*q==4-4*n-2*d,e>2*q,2*n+d<=2-e])
test('matter_sign',[e==1,q==1-n-d/2,4*q<=e,4*n+2*d<3])
test('raw_ambiguity',[e==1,n==.5,q==1-n-d/2,d<.009,d>0,2*q<e],z.sat)
test('robust',[e==1,n>.505,q==1-n-d/2,d>=-.0092,e<=2*q])
test('tent',[x>=0,x<=1.417,y>=0,y<=1.417,b>=0,b<=1.417,16*(x-2*y+b)>45.344])
test('optimal',[p>=0,t>0,p*t*t<8,x>=0,y<=p*t*t/4,y-x==2])
test('twisted',[x==1,y==2,b==.85,t==.1,q==-32*b*b*t**4*(y*y-x*x),q>=0])
test('hidden_arrangement',[x==1,y==2,t==.1,x*x*t*t!=y*y*t*t],z.sat)
test('two_guesses',[x<-.343,y>-.264,z.Abs(p-x)<=.039,z.Abs(p-y)<=.039])
test('same_order',[x>1,y>1,x*y==6,x!=y],z.sat)
test('phase_null',[x>0,y>0,x==y,x*x!=y*y])
test('bounded_linear',[x>=0,x<=1+.0875*x,y<=.0875*y+.08*x,y>=.097])
for prec in [128,192]:
 ctx.prec=prec
 C=(1+A('1.01').sqrt()).sqrt()
 err=32*C/10000
 assert C<A('1.417') and err<A('.00454')
 l=A('.0016');h=A(10);rho=(6/A(200)**2+l)*h**2/2
 lin=l*h*h/2/(1-rho)**2
 assert lin<A('.097')
 print(prec,'virial error',err.str(12),'linear gain',lin.str(12))
 k=A('.1');a=A('.85')
 print('twist ΔΘsecond',(-32*a*a*k**4*3).str(12))
 for i,row in enumerate(rows('twist')):
  if row[2]=='15.0':
   w=A(row[6],'1e-10')
   assert (w< -A(1)/3 if row[1]=='1' else w> -A(1)/3)
 counts=0;miss=0;undecided=0
 def box(s):return A(s,'1e-8')
 for row in rows('tent'):
  E,N,yp,q,raw,corr,w,sec,drag=map(box,row[2:])
  assert E<A('1.01') and abs(q-corr)<A('.00043') and abs(q-raw)<A('.0012')
  assert abs(raw-1+N)<A('3e-8') and abs(3*w*E-E+4*q)<A('2e-7')
  if abs(2*raw-E)<A('.0092'):undecided+=1
  elif not (2*raw-E)*(2*q-E)>0:miss+=1
  counts+=1
 assert miss==0
 print('printed windows',counts,'guard band',undecided,'wrong outside',miss)
 for i in [4,6,8,22,23]:
  row=rows('table')[i]
  assert box(row[10])<A('.002') and row[11]=='1' and int(row[13])>0 and 4*box(row[16])>A('.1')
 for i in [22,23]:
  vals=[row for row in rows('closure') if row[0]==str(i) and row[3]=='1100']
  assert len(vals)==2
  assert abs(box(vals[1][9]))>A('.9')
  print('new synthetic ΔlogZ',i,(box(vals[1][11])-box(vals[0][11])).str(9))
a=np.loadtxt('table.log',skiprows=1)[[4,6,8]]
for j in [12,15,17,18]:print('held col',j,'mean/sd',a[:,j].mean(),a[:,j].std(ddof=1))
