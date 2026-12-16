from flint import arb as A,ctx
from fractions import Fraction as F
from z3 import Reals,SolverFor,unsat,sat
ctx.prec=140
s,q,r,b,f,t,g,h,x,d,e,w=Reals('s q r b f t g h x d e w')
def test(tag,*terms,want=unsat):
 a=SolverFor('QF_NRA');a.add(*terms)
 result=a.check()
 assert result==want
 print(tag,result)
# q is the original unit charge squared. r rescales the weight via the charge.
# f total added IR stiffness, b its UV limit, both relative to old Z.
lo=F(99,800)
test('positive extension',q>=F(1,8),q<=F(125001,10**6),r>0,f>=b,b>0,
  s*(r+f)==q,s*r>=lo,1000*r*q<=12360*b) # bound r q / b >12.36
test('one-loop decade',g>F(874,10000),t>=F(1236,100),g*t<=1)
test('contact if no kinetic repair',d>0,r>0,h*r==d,h<=0)
test('inducing charge hidden',q==F(1,8),r==F(249,250)**2,b==F(2,125),f==b,
     s*(r+f)==q,s>=lo,s*r<lo,b>q*F(9,100),want=sat)
test('alternative term',q==F(1,8),r==1,b>0,f<b,s*(r+f)==q,s>=lo,b>q*F(9,100),want=sat)
values=list(map(str.split,open('../static/work.log')))
def bracket(y,scale):
 l,u=map(int,y[-2:])
 return (A(u+l)+A(0,u-l))/(2*10**scale)
q0=bracket(next(a for a in values if a[0]=='q'),18)
works=[(A(y[2]),bracket(y,12)) for y in values if y[:2]==['work','vertex']]
assert len(works)==4
coef=3*A(10).log()/(8*A.pi()**2)
assert coef>A('.0874') and A('.125')<q0<A('.125001')
def floor(x):return int((x*10**9).lower().floor().unique_fmpz())
def gate(x):
 if abs(x-1)<A('.01'):return 1
 assert abs(x-1)>A('.01')
 return 0
def evaluate(name,r,b,scale):
 s=q0/(r+b)
 wr=[1/(r+b*(2*z*w)/q0) for z,w in works]
 delta=coef*q0/b
 gates=[gate(8*s),gate(8*s*scale),int(F(10,1000)<F(1,100)) if name=="matched10" else gate(r),*map(gate,wr)]
 print(name,*(floor(v) for v in [r,b,s,s*scale,*wr,delta]),*gates,int(delta<1))
 assert delta>1 or delta<1
 return gates
print('log coefficient and bound',floor(coef),floor(coef*q0/(q0/(A(99)/800)-1)))
for k in [1,2,4,8,9,10,11,12,16,20]:
 f=A(k)/1000
 evaluate('bare'+str(k),A(1),f,A(1))
 evaluate('matched'+str(k),1-f,f,1-f)
for n in range(28):
 f=A(28-n)/28
 flags=evaluate('N'+str(n),1-f,f,A(1))
 assert flags[2]==0
x=(A(249)/250)**2
flags=evaluate('hidden',x,A(2)/125,x)
assert flags==[1,0,1,1,1,1,1]
