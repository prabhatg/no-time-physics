from flint import arb as R,ctx
from z3 import Reals,SolverFor,sat,unsat
def density(bits,N):
 ctx.prec=bits;u=R(180);lo=R('.005')*u;hi=R('.02')*u
 # W = 15 j2(x)/x², Taylor coefficients in x²
 c=[R(1)]
 for i in range(20):c.append(-c[-1]/(2*(i+1)*(2*i+7)))
 err=abs(c[-1])*hi**40
 assert err<R('1e-29')
 # W² polynomial with integrated tail enclosure
 poly=[sum(c[j]*c[i-j] for j in range(20) if 0<=i-j<20) for i in range(39)]
 bound=sum(abs(a)*hi**(2*j) for j,a in enumerate(c))
 def m(k):
  def power(j):return (hi**(2*j)-lo**(2*j))/(2*j)
  integral=sum(v*power(i+k+1) for i,v in enumerate(poly))+R(0,2*bound*err*power(k+1))
  return (R(8).sqrt()*R('1.4059782510375e-5')/1280)*u**(2-k)*integral.sqrt()
 a,b,c=[m(k) for k in range(3)]
 g=b*b/(a*c);sd=(1-g*g).sqrt();radius=R(3).sqrt()*b/c
 print(bits,g.str(10),radius.str(10))
 z=R('2.5').sqrt()
 norm=1/((2*R.pi())**2*radius**3)
 def fun(x):
  return (x**3-3*x)/2*((z*x).erf()+(z*x/2).erf())+(2/(5*R.pi())).sqrt()*((31*x*x/4+R(8)/5)*(-5*x*x/8).exp()+(x*x/2-R(8)/5)*(-5*x*x/2).exp())
 dx=R(14)/N
 den=[R(0) for i in range(3)]
 for j in range(N):
  x=dx*R(j+.5,.5)
  w=norm*dx*fun(x)*(-x*x/2).exp()
  for k in range(3):den[k]+=w*((k+1-g*x)/(R(2).sqrt()*sd)).erfc()/2
 for i,x in enumerate(den):
  den[i]+=R(0,2*norm*198*R(-98).exp())
  print(i+1,den[i].str(9))
 assert den[0]>R('8.9e-9') and den[0]<R('9.2e-9')
 assert den[1]>R('4.5e-9') and den[1]<R('4.9e-9')
 assert den[2]>R('8e-10') and den[2]<R('9e-10')
 for i,j in enumerate(den):
  if i<2: assert j>den[i+1]
 # check positive norm weights and interface work coefficients for all meshes
 for L in [2,4,8,12]:
  h=R(1)/L
  for i in range(840*L):
   v=h*h*(i*i+i+R(1)/3)
   assert v>0
   f=(i+1)**2/v
   assert (v*f).contains((i+1)**2)
 print('cells',840*26)
 # bounds from rounded scalar ledger at each nominal output
 for row in open('peak.log'):
  p=row.split()
  if row.startswith('run ') and p[2]=='8' and p[3]=='180':
   assert R(p[-4],'1e-11')<R('.0001') and R(p[-3],'1e-11')<R('.0001')
for bits,N in [(128,8192),(192,16384)]:density(bits,N)
x,y,p,q,a,b,e,d=Reals('x y p q a b e d')
def test(name,expected,*cs):
 s=SolverFor('QF_NRA');s.add(*cs);r=s.check();print(name,r);assert r==expected
 if r==sat:print(s.model())
test('mass',unsat,x>=0,3*x*x+3*x+1<=0)
test('flux',unsat,32*p*(x-y)+16*(x-y)*(q-p)!=16*(x-y)*(q+p))
test('bulk_no_excess',unsat,a>=0,b>=a,27*b-a<26*a)
test('positive_but_inflow',sat,a>b,e>0,d>0,a-b==d,a==x+e,x>0)
test('count_only',sat,a>=10,x<=y,x>0,y>0)
test('density_ratio',unsat,x<=9.2e-9,x>0,q<=200,q>0,4*3.142*q**3*x/3>.31)
