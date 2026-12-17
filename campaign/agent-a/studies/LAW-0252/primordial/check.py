from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
x,y,z,d,f,j,n,m,q,w=Reals('x y z d f j n m q w')
def test(label,expected,*args):
 s=Solver();s.add(*args);result=s.check()
 print(label,result);assert result==expected
test('positive shift',unsat,d>=0,d<=1,x*x<=d*d,(y+x*z)**2+z*z>(1+d)**2*(y*y+z*z))
test('mass cost',unsat,j>=0,n>=0,m>0,q>0,j<=q*n,m*n<=x,m*j>q*x)
test('passive bootstrap',unsat,x>=0,x<=2,y<=2*x,y>=100)
test('dense seed',sat,x==60,y<=2*x,y>=100)
test('absent carrier mass',sat,n>0,j==n,m==0,m*n<=1,j>1000)
test('drude',unsat,w>0,4*w*(x*y-w*y*y)>x*x)
test('phase kicks',sat,x==1,y==1,z==0,(x+y)**2+z*z>2)
def show(*a):print(*[v.str(9) if isinstance(v,A) else v for v in a])
for ctx.prec in (128,192):
 print('bits',ctx.prec)
 pi=A.pi()
 M=A('2.435e18');G=A(1500);m=A('5e-12');H=G**2/(3*M**2).sqrt()
 a=A('[1.8877 +/- 0.0001]')/10**9
 C=A('[8.7041e-5 +/- 1e-9]');b=A('[.01749 +/- .00001]')
 # φ² correction to V'' and quartic from the square
 quartic=3*H**2*(C/a**2-b**2/(4*M**2))
 mt=3*H**2*(b-a*a/(2*M*M))
 show('quartic magnitude, |mass| eV, cutoff eV, sensitivity',quartic,mt.sqrt()*1e9,(mt*16*pi**2/(3*quartic)).sqrt()*1e9,3*quartic*G**2/(16*pi**2*mt))
 assert quartic>0 and mt>0 and 3*quartic*G**2>10**19*16*pi**2*mt
 def F(v):return 1-(a*v+b*v*v/2+C*v**4/(4*a*a))/(2*M*M)
 l=A(1180000);u=A(1181000);v=A(1500000)
 assert F(l)>0 and F(u)<0 and F(-v)<-1.001 and F(v)<-1.001
 assert C*v**3/a**2>a
 show('F at ±bound',F(v),F(-v))
 dur=5200/m;P=150*m;K=10**12
 R=G**4*A('1e-48');D=pi**2*A('106.75')*170**4/30
 for r in ['.0025','.005','.01','.02','1e-10']:
  d=v/(M*A(r));L=P*(2*d+d**2)
  # g=.3, carrier mass at least 100 GeV
  gamma=d*K*A('.3')*(2*R).sqrt()/100
  gammaD=d*K*A('.3')*(2*D).sqrt()/100
  Q=d**2*10000
  show('f/M d soft massive drude naive_massive',r,d,L*dur,gamma*dur,Q*dur,gammaD*dur)
  if r!='1e-10':
   assert d<A('1e-9') and (L+gamma+Q)*dur<A('.69') and ((L+gamma+Q)*dur).exp()<2
   assert (1+d)**2<2 and gammaD*dur>1
  else:assert d>A('.006') and L*dur>100
 show('tensor',2*H**2/(pi**2*M**2*(1+4*(H/m)**2)*A('2.1e-9')))
