import z3 as z
from flint import ctx,arb as R
from search import candidate,rot
import itertools
a,b,deck=candidate()
print(a,b,deck)
n=len(a)
assert n==24
def blocks(s,lag):
 return [sum(1<<j for j,k in enumerate(lag) if s[(i+k)%n]=='1') for i in range(n)]
for s in (a,b):
 assert len(s)==24 and all(s[i]!=s[i+12] for i in range(12))
for lag in itertools.product(range(n),repeat=2):
 assert sorted(blocks(a,(0,*lag)))==sorted(blocks(b,(0,*lag)))
print('full 3-deck',n*n*n)
def four(s):
 return [i for i,c in enumerate(blocks(s,range(4))) if c==15]
print('1111',four(a),four(b))
assert len(four(a))==3 and len(four(b))==4
def test(label,rules,status=z.unsat):
 s=z.Solver();s.add(*rules);q=s.check()
 print(label,q)
 assert q==status
 if q==z.sat:print(s.model())
i,j=z.Ints('i j')
x,y,t,r,g=z.Reals('x y t r g')
test('rigid',[i>=0,i<24,z.Or(*[z.And(i==k,z.BoolVal(rot(s,k)==b)) for s in (a,a[::-1]) for k in range(24)])])
test('firstFour',[r==1/8,t>=0,t<1.375,x>=3-t-r,x<=t+r])
test('fifth',[r==1/8,t<=1.85,x>=4-t-r,x<=t+r])
test('fourWitness',[r==1/8,t==1.85,x==1.5,x>3-t-r,x<t+r],z.sat)
test('innerCone',[x>=1.45,x<=1.55,y>=1.45,y<=1.55,t>=1.70,t<=1.75,
                  z.Or(z.Abs(x-y)>1.85-t,y<3.125-t,y>t-.125)])
test('ambiguity',[x>-.268,y<-.5846,z.Abs(x-g)<=.158,z.Abs(y-g)<=.158])
test('distinctCount',[i==len(four(a)),j==len(four(b)),i<j],z.sat)
for prec in (128,192):
 ctx.prec=prec
 T=R('1.85');amp=R('1e-6')
 assert (-R(1)/3).exp()>R('.5')
 assert T*T/2<2
 assert amp/2+amp**3<amp
 # |u-Av| <= A^3 for |u|<=A. The cubic substitution error is <=2A^5.
 assert 2*(3+amp**2)/4<=2
 c=2*24*R('.05')*R('.10')**2*(R(1)/32)**4/(4*2*24)
 assert c>R('1.19209e-10')
 print(prec,'coefficient floor',c.str(9))
 bound=(16*(amp**4*c-6*amp**6)-8*amp**8)/3
 print('pressure integral floor',bound.str(9))
 assert bound>R('6e-34')
 rows=[s.split() for s in open('score.log') if s[0].isdigit()]
 assert len(rows)==24
 hits=0
 for start in range(0,len(rows),4):
  s=rows[start:start+4]
  def v(i,j):return R(s[i][j],'1e-9')
  if abs(v(2,13))>R('.01') and abs(v(2,13)-v(1,13))<R('.005'):hits+=1
  if start==8:assert v(2,10)>-R(1)/3 and v(2,11)<-R(1)/3
 print('successes',hits)
 assert hits==4
